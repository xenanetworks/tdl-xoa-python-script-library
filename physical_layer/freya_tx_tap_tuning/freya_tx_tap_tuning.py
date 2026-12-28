################################################################
#
#                   Z800 FREYA TX TAP TUNING
#
# This script show you how to adjust the TX tap values on Z800
# Freya modules.
#
# There are 3 ways to adjust the TX taps:
# 1. Using the native values that has no unit (NATIVE).
# 2. Using the mV/dB values (LEVEL).
# 3. Using the IEEE coefficient values (IEEE).
#
# Changing the taps using either of the 3 methods will update
# the corresponding values of the other 2.
#
################################################################

import asyncio
import logging
import sys
from pathlib import Path

from xoa_driver import modules
from xoa_driver.hlfuncs import mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.20.1.170"
USERNAME = "XOA"
PORT = "0/0"
SERDES = 0


async def freya_tx_tune(chassis_ip: str, username: str, serdes_id: int, port_str: str) -> None:

    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis_ip, username) as tester:
        # Access module
        _mid = int(port_str.split("/")[0])
        module_obj = tester.modules.obtain(_mid)
        if not isinstance(module_obj, modules.Z800FreyaModule):
            logging.info("The module is not a Freya module")
            logging.info("Abort")
            return None

        # Reserve and reset the port.
        port_obj = await mgmt.obtain_port_by_id(tester=tester, port_id=port_str)
        await mgmt.reserve_ports(ports=[port_obj], reset=True)
        # Read serdes lane count from port
        resp = await port_obj.capabilities.get()
        _serdes_cnt = resp.serdes_count

        if serdes_id + 1 > _serdes_cnt:
            logging.info(f"Serdes lane {serdes_id} doesn't exit. There are {_serdes_cnt} serdes lanes on this port.")
            await mgmt.release_ports(ports=[port_obj])
            return None

        # set using NATIVE
        logging.info("Write (native): pre3=0, pre2=0, pre=3, main=42, post=0")
        await port_obj.layer1.serdes[serdes_id].medium.tx.native.set(tap_values=[0, 0, 3, 42, 3])

        # get using NATIVE, LEVEL, and IEEE
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.native.get()
        logging.info(f"Read (native):  {resp.tap_values}")
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.level.get()
        logging.info(f"Read (level):  {resp.tap_values}")
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.ieee.get()
        logging.info(f"Read (IEEE):  {resp.tap_values}")

        # set using LEVEL
        logging.info("Write (level): pre3=0.0 dB, pre2=0.0 dB, pre=1.2 dB, main=483 mV, post=0.0 dB")
        await port_obj.layer1.serdes[serdes_id].medium.tx.level.set(tap_values=[0, 0, 12, 483, 0])

        # get using NATIVE, LEVEL, and IEEE
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.native.get()
        logging.info(f"Read (native):  {resp.tap_values}")
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.level.get()
        logging.info(f"Read (level):  {resp.tap_values}")
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.ieee.get()
        logging.info(f"Read (IEEE):  {resp.tap_values}")

        # set using IEEE
        logging.info("Write (level): pre3=0.0, pre2=0.0, pre=-0.034, main=0.483, post=0")
        await port_obj.layer1.serdes[serdes_id].medium.tx.ieee.set(tap_values=[0, 0, -34, 483, 0])

        # get using NATIVE, LEVEL, and IEEE
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.native.get()
        logging.info(f"Read (native):  {resp.tap_values}")
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.level.get()
        logging.info(f"Read (level):  {resp.tap_values}")
        resp = await port_obj.layer1.serdes[serdes_id].medium.tx.ieee.get()
        logging.info(f"Read (IEEE):  {resp.tap_values}")

        # Release the port.
        await mgmt.release_ports(ports=[port_obj])


async def main() -> None:
    setup_logging()
    await freya_tx_tune(
        chassis_ip=CHASSIS_IP,
        username=USERNAME,
        serdes_id=SERDES,
        port_str=PORT,
    )


if __name__ == "__main__":
    asyncio.run(main())
