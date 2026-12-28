################################################################
#
#                   GRATUITOUS ARP
#
# This script show you how to send a gratuitous ARP
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve and reset a port
# 3. Configure a stream carrying a gratuitous ARP packet
# 4. Send the ARP packets for 10 seconds
# 5. Release the port
#
################################################################

import asyncio
import sys
from pathlib import Path

from xoa_driver import enums, modules, utils
from xoa_driver.hlfuncs import headers
from xoa_driver.misc import Hex

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, reserved_ports  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "demo.xenanetworks.com"
USERNAME = "simple_arp"
PORT = "2/0"
ARP_FPS = 1
DURATION = 10  # seconds


async def gratuitous_arp(chassis: str, username: str, port_str: str, fps: int, duration: int) -> None:
    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis, username) as tester:

        # Access the module on the tester
        _mid = int(port_str.split("/")[0])
        module = tester.modules.obtain(_mid)

        if isinstance(module, modules.E100ChimeraModule):
            return None # commands which used in this example are not supported by Chimera Module

        # Forcibly reserve the TX port and reset it. It is released when the block exits.
        async with reserved_ports(tester, [port_str]) as (port,):

            await asyncio.sleep(5)

            # Configure the port with minimal necessary settings after reset
            await utils.apply(
                port.comment.set(comment="gratuitous arp sim port"),
                port.tx_config.enable.set_on()
            )
            # Create a stream on the port
            stream = await port.streams.create()

            # Configure the stream
            await utils.apply(
                # Enable the stream
                stream.enable.set_on(),
                # Stream description
                stream.comment.set("gratuitous arp"),
                # Stream fps rate
                stream.rate.pps.set(stream_rate_pps=fps),
                # Stream header structure
                stream.packet.header.protocol.set(segments=[
                    enums.ProtocolOption.ETHERNET,
                    enums.ProtocolOption.ARP,
                    ]),
                # Stream packet size
                stream.packet.length.set(length_type=enums.LengthType.FIXED, min_val=68, max_val=68),
                # Stream payload
                stream.payload.content.set(
                    payload_type=enums.PayloadType.PATTERN,
                    hex_data=Hex("0000")
                    ),
                # Stream test ID. (set to -1 to disable)
                stream.tpld_id.set(test_payload_identifier = 0),
                # Set FCS checksum on
                stream.insert_packets_checksum.set_on()
            )
            # Configure the stream header value
            eth = headers.Ethernet()
            eth.src_mac = "0000.0000.0002"
            eth.dst_mac = "0000.0000.0003"
            eth.ethertype = headers.EtherType.ARP
            arp = headers.ARP()
            arp.opcode = headers.ARPOpcode.Request
            arp.sender_mac = eth.src_mac
            arp.sender_ip = "1.1.1.2"
            arp.target_mac = eth.dst_mac
            arp.target_ip = "1.1.1.3"
            await stream.packet.header.data.set(hex_data=Hex(str(eth)+str(arp)))

            # Start traffic on the port for the configured duration
            await port.traffic.state.set_start()
            await asyncio.sleep(duration)
            await port.traffic.state.set_stop()


async def main() -> None:
    await gratuitous_arp(chassis=CHASSIS_IP, username=USERNAME, port_str=PORT, fps=ARP_FPS, duration=DURATION)


if __name__ == "__main__":
    asyncio.run(main())
