"""Connect, reserve and clean-up helpers shared by the example scripts."""

from __future__ import annotations

import logging
from collections.abc import AsyncIterator, Sequence
from contextlib import asynccontextmanager

from xoa_driver import enums, ports, testers
from xoa_driver.hlfuncs import mgmt
from xoa_driver.utils import apply

DEFAULT_PASSWORD = "xena"
DEFAULT_TCP_PORT = 22606


def setup_logging(log_file: str | None = "test.log", level: int = logging.DEBUG) -> None:
    """Log to the console and, if ``log_file`` is given, append to that file."""
    handlers: list[logging.Handler] = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(filename=log_file, mode="a"))
    logging.basicConfig(format="%(asctime)s  %(message)s", level=level, handlers=handlers, force=True)


def log_connection(chassis: str, username: str) -> None:
    logging.info("===================================")
    logging.info(f"{'Connect to chassis:':<20}{chassis}")
    logging.info(f"{'Username:':<20}{username}")


@asynccontextmanager
async def connect(
    chassis: str,
    username: str,
    password: str = DEFAULT_PASSWORD,
    tcp_port: int = DEFAULT_TCP_PORT,
    enable_logging: bool = False,
) -> AsyncIterator[testers.L23Tester]:
    """Connect to an L23 tester; the session is logged off when the block exits."""
    async with testers.L23Tester(
        host=chassis,
        username=username,
        password=password,
        port=tcp_port,
        enable_logging=enable_logging,
    ) as tester:
        log_connection(chassis, username)
        yield tester


@asynccontextmanager
async def reserved_ports(
    tester: testers.L23Tester,
    port_ids: Sequence[str],
    reset: bool = True,
) -> AsyncIterator[tuple[ports.GenericL23Port, ...]]:
    """Obtain ports by ``"module/port"`` IDs, reserve them (forcibly), and release them on exit.

    Only ports that this helper reserved are released, and they are released even if
    reserving or resetting a later port fails. Ports that were already reserved by you
    on entry are left reserved.
    """
    acquired: list[ports.GenericL23Port] = []
    try:
        port_objs = tuple(await mgmt.obtain_ports_by_ids(tester=tester, port_ids=list(port_ids)))
        for port in port_objs:
            status = (await port.reservation.get()).status
            if status != enums.ReservedStatus.RESERVED_BY_YOU:
                acquired.append(port)
                if status == enums.ReservedStatus.RESERVED_BY_OTHER:
                    await apply(port.reservation.set_relinquish(), port.reservation.set_reserve())
                else:
                    await port.reservation.set_reserve()
            if reset:
                await port.reset.set()
        yield port_objs
    finally:
        await _release_acquired(acquired)


async def _release_acquired(port_objs: Sequence[ports.GenericL23Port]) -> None:
    # Release only ports still held by this session, so another user's reservation is never relinquished,
    # and log failures so they neither stop the remaining releases nor mask the original exception.
    for port in port_objs:
        try:
            if (await port.reservation.get()).status == enums.ReservedStatus.RESERVED_BY_YOU:
                await port.reservation.set_release()
        except Exception:
            logging.exception("Failed to release port %s/%s", port.kind.module_id, port.kind.port_id)
