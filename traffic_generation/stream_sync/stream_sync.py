################################################################
#
#                   SERVER-CLIENT STREAM SYNC
#
# This script will help you access the streams that are created
# on the port already.
#
# Streams, once created on a port, will stay on the port until
# you explicitly remove them or reset the port.
#
# Using XOA Python API, you can write your own code to
# "synchronize" your Python code to the server status so your
# Python script can also access those streams on the port.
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


async def stream_sync(chassis: str, username: str, port_str: str) -> None:
    # create tester instance and establish connection
    async with connect(chassis, username) as tester:
        module_obj = tester.modules.obtain(int(port_str.split("/")[0]))
        if isinstance(module_obj, modules.E100ChimeraModule):
            return None

        # release the module so its ports can be reserved
        await mgmt.release_modules(modules=[module_obj], should_release_ports=False)

        # reserve the port by force without resetting it (a reset would remove the streams).
        port_obj = await mgmt.obtain_port_by_id(tester=tester, port_id=port_str)
        await mgmt.reserve_ports(ports=[port_obj], reset=False)
        # synchronize the streams on the physical port and the stream indices on the port object
        await port_obj.streams.server_sync()

        logging.info(f"Number of streams on the port: {len(port_obj.streams)}")
        for i in range(len(port_obj.streams)):
            stream = port_obj.streams.obtain(i)
            resp = await stream.comment.get()
            logging.info(f"Stream [{i}] : {resp.comment}")

        # Release the port.
        await mgmt.release_ports(ports=[port_obj])


async def main() -> None:
    setup_logging()
    await stream_sync(chassis=CHASSIS_IP, username=USERNAME, port_str=PORT)


if __name__ == "__main__":
    asyncio.run(main())
