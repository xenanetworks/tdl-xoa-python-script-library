################################################################
#
#                   PCAP REPLAY AND CAPTURE
#
# This example uses one Xena port to replay pcap packets and
# another one to capture.
#
# It uses a third-party package called scapy to read a pcap file
# and send each packet.
#
# Captured packets are saved into another pcap file.
#
################################################################

import asyncio
import logging
import sys
from pathlib import Path

from scapy.all import Raw, rdpcap, wrpcap
from xoa_driver import enums, modules
from xoa_driver.hlfuncs import mgmt
from xoa_driver.misc import Hex

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.66"
USERNAME = "XOA"
REPLAY_PORT = "7/0"
CAPTURE_PORT = "7/1"
PCAP_FILENAME = "replay.pcap"
CAPTURED_FILENAME = "capture.pcap"
CAPTURE_WAIT = 10  # seconds to wait after replay before stopping the capture


async def pcap_replay_capture(
    chassis: str,
    username: str,
    replay_file: str,
    replay_port_str: str,
    capture_file: str,
    capture_port_str: str,
    capture_wait: int,
) -> None:

    # create tester object and establish connection using context manager with statement
    async with connect(chassis, username) as tester:
        # get replay module object
        replay_module_obj = tester.modules.obtain(int(replay_port_str.split("/")[0]))
        if isinstance(replay_module_obj, modules.E100ChimeraModule):
            return None

        # get capture module object
        capture_module_obj = tester.modules.obtain(int(capture_port_str.split("/")[0]))
        if isinstance(capture_module_obj, modules.E100ChimeraModule):
            return None

        # reserve the port objects.
        await mgmt.release_modules(modules=[replay_module_obj, capture_module_obj], should_release_ports=False)
        replay_port_obj, capture_port_obj = await mgmt.obtain_ports_by_ids(
            tester=tester, port_ids=[replay_port_str, capture_port_str]
        )
        await mgmt.reserve_ports(ports=[replay_port_obj, capture_port_obj], reset=True)
        # configure capture trigger criteria
        await capture_port_obj.capturer.state.set(on_off=enums.StartOrStop.STOP)
        await capture_port_obj.capturer.trigger.set(
            start_criteria=enums.StartTrigger.ON,
            start_criteria_filter=0,
            stop_criteria=enums.StopTrigger.FULL,
            stop_criteria_filter=0,
        )

        # configure packets to keep
        await capture_port_obj.capturer.keep.set(kind=enums.PacketType.ALL, index=0, byte_count=-1)

        # start capture
        await capture_port_obj.capturer.state.set(on_off=enums.StartOrStop.START)

        # start replay on the replay port
        packet_list = rdpcap(filename=replay_file, count=-1)
        for i in range(len(packet_list)):
            pkt_hexstr = Raw(packet_list[i]).load.hex()
            await replay_port_obj.tx_single_pkt.send.set(hex_data=Hex(pkt_hexstr))
            logging.info(f"Send packet #{i}: {pkt_hexstr}")

        await asyncio.sleep(capture_wait)

        # stop capture
        await capture_port_obj.capturer.state.set(on_off=enums.StartOrStop.STOP)
        # await port.capturer.state.set_stop()  # this is a shortcut func

        # check capture status
        resp = await capture_port_obj.capturer.stats.get()
        logging.info(f"Capture status: {'running' if resp.status == 0 else 'stopped'}")
        logging.info(f"Number of captured packets: {resp.packets}")

        # read captures packets from the buffer and show them one by one
        _packet_list = await capture_port_obj.capturer.obtain_captured()
        cap_packet_list = []
        for i in range(len(_packet_list)):
            resp = await _packet_list[i].packet.get()
            pkt_hexstr = resp.hex_data
            logging.info(f"Capt packet # {i}: {pkt_hexstr}")
            _pkt_bytes = bytes.fromhex(pkt_hexstr)
            cap_packet_list.append(_pkt_bytes)
        wrpcap(filename=capture_file, pkt=cap_packet_list)

        # Release the ports.
        await mgmt.release_ports(ports=[replay_port_obj, capture_port_obj])


async def main() -> None:
    setup_logging()
    await pcap_replay_capture(
        chassis=CHASSIS_IP,
        username=USERNAME,
        replay_file=PCAP_FILENAME,
        replay_port_str=REPLAY_PORT,
        capture_file=CAPTURED_FILENAME,
        capture_port_str=CAPTURE_PORT,
        capture_wait=CAPTURE_WAIT,
    )


if __name__ == "__main__":
    asyncio.run(main())
