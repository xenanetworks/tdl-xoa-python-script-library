################################################################
#
#                   SUPPRESS EXCEPTION
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve a module (forcibly)
# 3. Send commands to a port and suppress the XmpStatusException
#    they may raise, so the script continues
#
################################################################

import asyncio
import sys
from contextlib import suppress
from pathlib import Path

from xoa_driver import exceptions, modules

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.20.1.253"
USERNAME = "XOA"
MODULE_ID = 0
PORT_ID = 0


async def suppress_exception(chassis: str, username: str, module_id: int, port_id: int) -> None:
    async with connect(chassis, username, enable_logging=True) as tester:
        my_module = tester.modules.obtain(module_id)

        if isinstance(my_module, modules.E100ChimeraModule):
            return None  # commands which used in this example are not supported by Chimera Module

        if my_module.is_reserved_by_me():
            await my_module.reservation.set_release()
        if not my_module.is_released():
            await my_module.reservation.set_relinquish()
        await my_module.reservation.set_reserve()

        my_port = my_module.ports.obtain(port_id)

        with suppress(exceptions.XmpStatusException):
            await my_port.eee.enable.set_off()  # type: ignore
            await my_port.eee.mode.set_off()  # type: ignore

        print("your script will ignore the exception BadStatus and continue")


async def main() -> None:
    setup_logging(log_file=None)
    await suppress_exception(chassis=CHASSIS_IP, username=USERNAME, module_id=MODULE_ID, port_id=PORT_ID)


if __name__ == "__main__":
    asyncio.run(main())
