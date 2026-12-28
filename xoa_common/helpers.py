"""Connect, reserve and clean-up helpers shared by the example scripts."""

from __future__ import annotations

import logging
from collections.abc import AsyncIterator, Sequence
from contextlib import asynccontextmanager

from xoa_driver import ports, testers
from xoa_driver.hlfuncs import mgmt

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
    """Obtain ports by ``"module/port"`` IDs, reserve them (forcibly), and release them on exit."""
    port_objs = await mgmt.obtain_ports_by_ids(tester=tester, port_ids=list(port_ids))
    await mgmt.reserve_ports(ports=list(port_objs), reset=reset)
    try:
        yield port_objs
    finally:
        await mgmt.release_ports(ports=list(port_objs))
