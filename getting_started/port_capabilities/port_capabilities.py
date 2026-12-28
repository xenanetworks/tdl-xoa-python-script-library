################################################################
#
#                   CHECK PORT CAPABILITIES
#
# What this script example does:
# 1. Connect to a tester
# 2. Read port capabilities
#
################################################################

import asyncio
import json
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.60"
USERNAME = "XOA"
PORT = "3/0"
LOG_FILE = "check_port_capabilities.log"


async def check_port_capabilities(chassis: str, username: str, port_str: str) -> None:
    async with connect(chassis, username) as tester:

        _mid = int(port_str.split("/")[0])
        _pid = int(port_str.split("/")[1])

        module = tester.modules.obtain(_mid)
        port = module.ports.obtain(_pid)

        # Use capabilities_ext that returns JSON
        resp = await port.capabilities_ext.get()
        logging.info(json.dumps(json.loads(resp.data), sort_keys=True, indent=4))

        # Use capabilities that returns object
        resp = await port.capabilities.get()
        logging.info(f"Max streams: {resp.max_streams_per_port}")
        logging.info(f"Max fps: {resp.max_pps}")


async def main() -> None:
    setup_logging(log_file=LOG_FILE)
    await check_port_capabilities(chassis=CHASSIS_IP, username=USERNAME, port_str=PORT)


if __name__ == "__main__":
    asyncio.run(main())
