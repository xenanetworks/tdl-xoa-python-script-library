#!/usr/bin/env python3
################################################################
#
#                   DHCP SERVER
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve and reset a port
# 3. Run a DHCPv4 server on the port (dhcp_core.server), which
#    answers DHCP DISCOVER/REQUEST messages until stopped
#
################################################################

import asyncio
import sys
from pathlib import Path

from xoa_driver import ports
from xoa_driver.hlfuncs import mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# dhcp_core package next to this script
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dhcp_core.server import DHCPServer, DHCPServerConfiguration  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.70"
USERNAME = "xena-dhcp-server"
PASSWORD = "xena"
PORT = "1/3"


def dhcp_config() -> DHCPServerConfiguration:
    configuration = DHCPServerConfiguration()
    configuration.debug = lambda msg: print(msg) # type: ignore
    configuration.network = '192.168.0.0'
    configuration.broadcast_address = '192.168.255.255'
    configuration.subnet_mask = '255.255.0.0'
    configuration.server_identifier = "192.168.10.1"
    configuration.ip_address_lease_time = 600
    # configuration.router = ["192.168.0.1"]
    # configuration.domain_name_server = ["8.8.8.8", "4.2.2.4"]
    return configuration


async def run_dhcp_server_service(chassis: str, username: str, password: str, port_str: str) -> None:
    # connecting to chassis
    async with connect(chassis, username, password=password) as tester:

        module_id, port_id = (int(x) for x in port_str.split("/"))
        module_obj = tester.modules.obtain(module_id)
        port_obj = module_obj.ports.obtain(port_id)

        # reserve the port. The server runs until stopped, so the port is not released.
        await mgmt.reserve_ports(ports=[port_obj], reset=True)

        if isinstance(port_obj, ports.E100ChimeraPort):
            raise TypeError(f"Expected a GenericL23Port, got {type(port_obj)}")

        dhcp_configuration = dhcp_config()

        server = DHCPServer(port_obj, dhcp_configuration)
        for ip in server.configuration.all_ip_addresses():
            assert ip == server.configuration.network_filter()
        await server.run()


async def main() -> None:
    setup_logging(log_file=None)
    await run_dhcp_server_service(chassis=CHASSIS_IP, username=USERNAME, password=PASSWORD, port_str=PORT)


if __name__ == "__main__":
    asyncio.run(main())
