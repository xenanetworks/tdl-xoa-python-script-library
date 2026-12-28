################################################################
#
#                   PUSH NOTIFICATION (SYNC MONITORING)
#
# What this script example does:
# 1. Connect to a tester
# 2. Catch port receive sync change event
# 3. Save data in csv file
#
################################################################

import asyncio
import csv
import logging
import sys
import time
from pathlib import Path

from xoa_driver import ports

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.60"
USERNAME = "xoa"
PORT = "6/0"
CSV_FILENAME = "sync_detection.csv"
LOG_FILE = "sync_detection.log"


class PushNotification:
    def __init__(self, chassis: str, username: str, port_str: str, csv_filename: str) -> None:
        self.previous_time = time.time()
        self.chassis = chassis
        self.username = username
        self.port_str = port_str
        self.csv_filename = csv_filename

    # this is the callback function when event change happens
    async def _change_sync_status(self, port: ports.GenericL23Port, v) -> None:
        port_id_str = f"{port.kind.module_id}-{port.kind.port_id}"
        sync_status_str = v.sync_status.name
        current_time = time.time()
        event_time_str = "{:.9f}".format(current_time)
        delta_time_str = "{:.9f}".format(current_time - self.previous_time)
        self.previous_time = current_time
        logging.info(f"{port_id_str}, {sync_status_str}, {event_time_str}, {delta_time_str}")
        with open(self.csv_filename, "a", newline="") as file:
            writer = csv.writer(file)
            dat = [port_id_str, sync_status_str, event_time_str, delta_time_str]
            writer.writerow(dat)

    async def push_notification(self) -> None:
        # Establish connection to a Valkyrie tester using Python context manager
        # The connection will be automatically terminated when it is out of the block
        async with connect(self.chassis, self.username) as tester:
            _mid = int(self.port_str.split("/")[0])
            _pid = int(self.port_str.split("/")[1])
            module = tester.modules.obtain(_mid)

            # Get the port to monitor
            port = module.ports.obtain(_pid)

            field = ["port", "status", "timestamp (sec)", "delta"]
            with open(self.csv_filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(field)

            port.on_receive_sync_change(self._change_sync_status)

            # Keep the connection open so sync change events keep arriving
            while True:
                await asyncio.sleep(1)


async def main() -> None:
    setup_logging(log_file=LOG_FILE)
    pn = PushNotification(chassis=CHASSIS_IP, username=USERNAME, port_str=PORT, csv_filename=CSV_FILENAME)
    await pn.push_notification()


if __name__ == "__main__":
    asyncio.run(main())
