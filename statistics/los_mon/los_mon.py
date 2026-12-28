################################################################
#
#                   LOS Monitor
#
# What this script example does:
# 1. Connect to a tester
# 2. Read which CMIS banks the transceiver supports
# 3. Continuously read the Latched RX LOS flags of all media lanes from the CMIS transceiver
#
################################################################

import asyncio
import sys
from pathlib import Path

from xoa_driver import modules

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.60"
USERNAME = "los_mon"
PORT = "3/0"
POLL_INTERVAL = 0.05  # seconds between each LOS flag poll

# CMIS Lane-Specific Output Status (Page 11h) registers
PAGE_LANE_SPECIFIC_OUTPUT_STATUS = 17
BYTE_LOS_FLAG_TX = 136  # Latched Tx LOS flags (not used by this example)
BYTE_LOS_FLAG_RX = 147  # Latched Rx LOS flags


# ---------------------------
# rx_los_mon
# ---------------------------
async def rx_los_mon(chassis: str, username: str, port_str: str, poll_interval: float) -> None:
    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis, username) as tester:
        # Access module index 0 on the tester
        _mid = int(port_str.split("/")[0])
        _pid = int(port_str.split("/")[1])
        module_obj = tester.modules.obtain(_mid)

        if isinstance(module_obj, modules.E100ChimeraModule):
            return None  # commands which used in this example are not supported by Chimera Module

        # Get the port on module as TX port
        port_obj = module_obj.ports.obtain(_pid)

        # Reading transceiver registers does not require the port to be reserved.
        # await mgmt.reserve_port(port_obj, reset=True)
        # await asyncio.sleep(1)

        # Supported Pages Advertising - BanksSupported
        # Banks supported for Pages 10h-1Fh
        banks_supported = 0
        resp = await port_obj.transceiver.access_rw_seq(page_address=0x01, register_address=124, byte_count=1).get()
        print(resp.value)
        banks_supported_field = int(resp.value, 16) & 0x03
        if banks_supported_field == 0x00:  # 00b: Bank 0 supported (8 lanes)
            banks_supported = 1
        elif banks_supported_field == 0x01:  # 01b: Banks 0 and 1 supported (16 lanes)
            banks_supported = 2
        elif banks_supported_field == 0x02:  # 10b: Banks 0-3 supported (32 lanes)
            banks_supported = 4
        else:
            banks_supported = 0

        # Lane-Specific Output Status (Page 11h)
        # Latched Rx LOS Flag, media lane <i>
        i = 0
        while True:
            for _bank in range(banks_supported):
                resp = await port_obj.transceiver.access_rw_seq_bank(
                    bank_address=_bank,
                    page_address=PAGE_LANE_SPECIFIC_OUTPUT_STATUS,
                    register_address=BYTE_LOS_FLAG_RX,
                    byte_count=1,
                ).get()
                out = [1 if int(resp.value, 16) & (1 << (8 - 1 - n)) else 0 for n in range(8)]
                print(f"{i} {resp.value} - {out}")
                i += 1
            await asyncio.sleep(poll_interval)


async def main() -> None:
    setup_logging()
    await rx_los_mon(chassis=CHASSIS_IP, username=USERNAME, port_str=PORT, poll_interval=POLL_INTERVAL)


if __name__ == "__main__":
    asyncio.run(main())
