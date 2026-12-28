################################################################
#
#                   SIMPLE ARP TABLE
#
# This script show you how to configure ARP table
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve and reset a port
# 3. Enable ARP and ping reply on the port
# 4. Configure the port's ARP table
# 5. Release the port
#
################################################################

import asyncio
import sys
from ipaddress import IPv4Address
from pathlib import Path

from xoa_driver import enums, modules
from xoa_driver.hlfuncs import mgmt
from xoa_driver.misc import ArpEntry, Hex

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "demo.xenanetworks.com"
USERNAME = "simple_arp_table"
PORT = "2/0"


async def simple_arp_table(chassis: str, username: str, port_str: str) -> None:
    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis, username) as tester:
        # Access the module on the tester
        _mid = int(port_str.split("/")[0])
        module = tester.modules.obtain(_mid)

        if isinstance(module, modules.E100ChimeraModule):
            return None  # commands which used in this example are not supported by Chimera Module

        # Forcibly reserve the TX port and reset it.
        port = await mgmt.obtain_port_by_id(tester=tester, port_id=port_str)
        await mgmt.reserve_ports(ports=[port], reset=True)
        await asyncio.sleep(5)

        # Configure the port with minimal necessary settings after reset
        await port.comment.set(comment="port with arp table")
        await port.tx_config.enable.set_on()
        # Enable ARP and Ping reply on Port
        await port.net_config.ipv4.arp_reply.set_on()
        await port.net_config.ipv4.ping_reply.set_on()
        # Configure ARP table entry list
        arp_table_entry_list = []
        arp_table_entry = ArpEntry(
            ipv4_address=IPv4Address("1.1.1.1"),
            prefix=24,
            patched_mac=enums.OnOff.OFF,
            mac_address=Hex("010101010101"),
        )
        arp_table_entry_list.append(arp_table_entry)
        # set ARP table for Port
        await port.arp_rx_table.set(entries=arp_table_entry_list)

        # Release the port.
        await mgmt.release_ports(ports=[port])


async def main() -> None:
    await simple_arp_table(chassis=CHASSIS_IP, username=USERNAME, port_str=PORT)


if __name__ == "__main__":
    asyncio.run(main())
