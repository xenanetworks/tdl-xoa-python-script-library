################################################################
#
#                   CHASSIS UPTIME
#
# What this script shows you how to monitor the chassis uptime
# and save it into a csv file
#
################################################################

import asyncio
import csv
import datetime
import logging
import sys
from pathlib import Path

from xoa_driver.hlfuncs import mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.153.122"
USERNAME = "XOA"
FILENAME = "sys_uptime.csv"
LOG_FILE = "chassis_uptime.log"
POLL_INTERVAL = 1  # seconds between uptime samples


async def chassis_uptime(chassis: str, username: str, csv_filename: str, poll_interval: float) -> None:
    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis, username) as tester:
        resp = await tester.version_str.get()
        print(f"Chassis version string: {resp.version_str}")
        resp = await tester.model_name.get()
        print(f"Chassis model name: {resp.name}")

        field = ["datetime", "sys uptime (sec)"]
        with open(csv_filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(field)
            while True:
                dat = []
                _time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                dat.append(_time_str)
                resp = await mgmt.get_chassis_sys_uptime(tester)
                dat.append(resp)
                writer.writerow(dat)
                logging.info(f"sys uptime = {resp}")
                await asyncio.sleep(poll_interval)


async def main() -> None:
    setup_logging(log_file=LOG_FILE)
    await chassis_uptime(chassis=CHASSIS_IP, username=USERNAME, csv_filename=FILENAME, poll_interval=POLL_INTERVAL)


if __name__ == "__main__":
    asyncio.run(main())
