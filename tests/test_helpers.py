"""Offline tests for xoa_common.helpers.reserved_ports, using fake ports instead of a tester."""

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from xoa_driver.enums import ReservedStatus

from xoa_common import helpers


class FakeReservation:
    def __init__(self, status: ReservedStatus, fail_reserve: bool) -> None:
        self.status = status
        self.fail_reserve = fail_reserve

    async def get(self):
        return SimpleNamespace(status=self.status)

    async def set_reserve(self):
        if self.fail_reserve:
            raise RuntimeError("reserve failed")
        self.status = ReservedStatus.RESERVED_BY_YOU

    async def set_release(self):
        self.status = ReservedStatus.RELEASED

    async def set_relinquish(self):
        self.status = ReservedStatus.RELEASED


class FakeReset:
    def __init__(self, fail: bool) -> None:
        self.fail = fail

    async def set(self):
        if self.fail:
            raise RuntimeError("reset failed")


class FakePort:
    def __init__(self, port_id: int, status=ReservedStatus.RELEASED, fail_reserve=False, fail_reset=False) -> None:
        self.kind = SimpleNamespace(module_id=0, port_id=port_id)
        self.reservation = FakeReservation(status, fail_reserve)
        self.reset = FakeReset(fail_reset)


def statuses(port_objs) -> list[ReservedStatus]:
    return [p.reservation.status for p in port_objs]


class ReservedPortsTest(unittest.IsolatedAsyncioTestCase):
    def patch(self, target, name, new) -> None:
        patcher = mock.patch.object(target, name, new)
        patcher.start()
        self.addCleanup(patcher.stop)

    def use_ports(self, port_objs: list[FakePort]) -> None:
        self.patch(helpers.mgmt, "obtain_ports_by_ids", mock.AsyncMock(return_value=port_objs))

    async def test_releases_ports_on_normal_exit(self) -> None:
        port_objs = [FakePort(0), FakePort(1)]
        self.use_ports(port_objs)
        async with helpers.reserved_ports(mock.Mock(), ["0/0", "0/1"]) as reserved:
            self.assertEqual(statuses(reserved), [ReservedStatus.RESERVED_BY_YOU] * 2)
        self.assertEqual(statuses(port_objs), [ReservedStatus.RELEASED] * 2)

    async def test_releases_reserved_ports_when_reset_fails_on_entry(self) -> None:
        port_objs = [FakePort(0), FakePort(1, fail_reset=True)]
        self.use_ports(port_objs)
        with self.assertRaisesRegex(RuntimeError, "reset failed"):
            async with helpers.reserved_ports(mock.Mock(), ["0/0", "0/1"]):
                self.fail("body must not run")
        self.assertEqual(statuses(port_objs), [ReservedStatus.RELEASED] * 2)

    async def test_releases_earlier_ports_when_a_later_reserve_fails(self) -> None:
        port_objs = [FakePort(0), FakePort(1, fail_reserve=True)]
        self.use_ports(port_objs)
        with self.assertRaisesRegex(RuntimeError, "reserve failed"):
            async with helpers.reserved_ports(mock.Mock(), ["0/0", "0/1"]):
                self.fail("body must not run")
        self.assertEqual(statuses(port_objs), [ReservedStatus.RELEASED] * 2)

    async def test_leaves_ports_it_did_not_reserve(self) -> None:
        owned_before = FakePort(0, status=ReservedStatus.RESERVED_BY_YOU)
        held_by_other = FakePort(1, status=ReservedStatus.RESERVED_BY_OTHER)
        self.use_ports([owned_before, held_by_other])

        # Taking over the second port fails, so it stays with the other user.
        async def failing_apply(*commands):
            for command in commands:
                command.close()
            raise RuntimeError("take-over failed")

        self.patch(helpers, "apply", failing_apply)
        with self.assertRaisesRegex(RuntimeError, "take-over failed"):
            async with helpers.reserved_ports(mock.Mock(), ["0/0", "0/1"]):
                self.fail("body must not run")
        self.assertEqual(
            statuses([owned_before, held_by_other]), [ReservedStatus.RESERVED_BY_YOU, ReservedStatus.RESERVED_BY_OTHER]
        )


if __name__ == "__main__":
    unittest.main()
