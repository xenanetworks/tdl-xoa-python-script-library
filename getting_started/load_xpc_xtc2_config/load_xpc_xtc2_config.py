################################################################
#
#                   LOAD XPC / XTC2 CONFIG
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve two ports
# 3. Load a port configuration file (.xpc) onto the first port
#    (loading a test case file (.xtc2) is shown as a commented-out alternative)
# 4. Start traffic on the first port for 10 seconds, then stop it
#
################################################################

import asyncio
import logging
import os
import sys
from pathlib import Path

from xoa_driver import modules
from xoa_driver.hlfuncs import config_io, mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.153.104"
USERNAME = "XOADev"
PORT1 = "7/0"
PORT2 = "9/0"
TESTCASE_PATH = "test.xpc"
TRAFFIC_DURATION = 10  # seconds


async def load_xpc_xtc2_config(
    chassis: str, username: str, port_str1: str, port_str2: str, testcase_path: str, duration: int
) -> None:
    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis, username) as tester:
        _mid1 = int(port_str1.split("/")[0])
        _pid1 = int(port_str1.split("/")[1])
        _mid2 = int(port_str2.split("/")[0])
        _pid2 = int(port_str2.split("/")[1])
        module_obj1 = tester.modules.obtain(_mid1)
        module_obj2 = tester.modules.obtain(_mid2)

        if isinstance(module_obj1, modules.E100ChimeraModule):
            await asyncio.sleep(0)
            return  # commands which used in this example are not supported by Chimera Module
        if isinstance(module_obj2, modules.E100ChimeraModule):
            await asyncio.sleep(0)
            return  # commands which used in this example are not supported by Chimera Module

        # Get the port objects
        port_obj1 = module_obj1.ports.obtain(_pid1)
        port_obj2 = module_obj2.ports.obtain(_pid2)

        # Forcibly reserve (without reset). The ports are re-reserved after loading the
        # config and are intentionally left reserved at the end.
        await mgmt.release_modules(modules=[module_obj1, module_obj2], should_release_ports=True)
        await mgmt.reserve_ports(ports=[port_obj1, port_obj2], reset=False)

        await asyncio.sleep(5)

        # -- Load Test Case Config Example --
        # logging.info(f"Load test case config from {testcase_path}")
        # path = os.path.join(os.path.dirname(__file__), f"{testcase_path}")
        # await config_io.load_testbed_config(tester=tester, path=path)

        # -- Load Port Config Example --
        logging.info(f"Load port config from {testcase_path}")
        path = os.path.join(os.path.dirname(__file__), f"{testcase_path}")
        await config_io.load_port_config(tester=tester, port=port_obj1, path=path)

        await asyncio.sleep(2)
        await mgmt.reserve_ports(ports=[port_obj1, port_obj2], reset=False)
        await asyncio.sleep(2)
        await port_obj1.traffic.state.set_start()
        await asyncio.sleep(duration)
        await port_obj1.traffic.state.set_stop()


async def main() -> None:
    setup_logging()
    await load_xpc_xtc2_config(
        chassis=CHASSIS_IP,
        username=USERNAME,
        port_str1=PORT1,
        port_str2=PORT2,
        testcase_path=TESTCASE_PATH,
        duration=TRAFFIC_DURATION,
    )


if __name__ == "__main__":
    asyncio.run(main())
