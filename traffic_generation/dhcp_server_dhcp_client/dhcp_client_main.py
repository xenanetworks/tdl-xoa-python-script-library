#!/usr/bin/env python3
################################################################
#
#                   DHCP CLIENT
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve and reset a port
# 3. Run DHCPv4 client sessions on the port (dhcp_core.client) to
#    acquire IP addresses from a DHCP server
# 4. Print the result and the offered IP address per MAC address
# 5. Release the port
#
################################################################

import asyncio
import sys
from pathlib import Path

from xoa_driver import modules
from xoa_driver.hlfuncs import mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# dhcp_core package next to this script
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dhcp_core.client import DhcpClient  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.70"
USERNAME = "xena-dhcp-client"
PASSWORD = "xena"
PORT = "1/2"

BASE_MAC = "04:F4:BF:00:00:00"  # first 3 bytes are fixed, last 3 bytes are random per request
NUM_REQUESTS = 100  # number of DHCP requests to send
NUM_RETRIES = 3  # retransmissions per request before giving up
TIMEOUT_MSEC = 3000  # response timeout per request in milliseconds


async def run_dhcp_client_sample(
    chassis: str,
    username: str,
    password: str,
    port_str: str,
    base_mac: str,
    num_requests: int,
    num_retries: int,
    timeout_msec: int,
) -> None:
    # connecting to chassis
    async with connect(chassis, username, password=password) as tester:
        module_obj = tester.modules.obtain(int(port_str.split("/")[0]))
        if isinstance(module_obj, modules.E100ChimeraModule):
            raise TypeError(f"Expected a GenericL23Port, got a port on {type(module_obj)}")

        # reserve the port.
        port_obj = await mgmt.obtain_port_by_id(tester=tester, port_id=port_str)
        await mgmt.reserve_ports(ports=[port_obj], reset=True)
        dhcp_handler = DhcpClient(port_obj)
        ret_error, address_dict, num_success, num_faliure = await dhcp_handler.get_dhcp_addresses(
            base_mac, num_requests, num_retries, timeout_msec
        )

        if ret_error == DhcpClient.Error.Success:
            print("The DHCP process ran Successfully")
            print(f"Number of Success: {num_success}, Number of Failure: {num_faliure}")
        else:
            print("Failed to run the DHCP process")

        for src_mac, dhcp_session in address_dict.items():
            print(f"{src_mac} -> {dhcp_session.offered_ip_addr}")

        # Release the port.
        await mgmt.release_ports(ports=[port_obj])


async def main() -> None:
    setup_logging(log_file=None)
    await run_dhcp_client_sample(
        chassis=CHASSIS_IP,
        username=USERNAME,
        password=PASSWORD,
        port_str=PORT,
        base_mac=BASE_MAC,
        num_requests=NUM_REQUESTS,
        num_retries=NUM_RETRIES,
        timeout_msec=TIMEOUT_MSEC,
    )


if __name__ == "__main__":
    asyncio.run(main())
