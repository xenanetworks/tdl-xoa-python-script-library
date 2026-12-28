################################################################
#
#                   PFC Example
#
# What this script example does:
# Create a PFC stream on the port to suppress a specific traffic
# class of the TX port traffic to a target fraction of the
# port speed.
#
#
# A PFC pause frame contains a 2-byte timer value for each CoS
# that indicates the length of time that the traffic needs to be
# paused. The unit of time for the timer is specified in pause
# quanta. A quanta is the time that is required for transmitting
# 512 bits at the speed of the port. The range is from 0 to 65535.
#
# To suppress a specific traffic class of the TX port traffic to a
# target fraction of the port speed, the following formula is used:
#
# PFC_fps = PortSpeed_bps/512/Quanta * (1-TargetFraction)
#
# e.g. if the port speed is 800Gbps, the quanta is 65535, and the
# target fraction is 40%, the PFC frames per second is
# 100_000_000_000/512/65535 * (1-0.4) = 14305 fps.
#
################################################################

################################################################
#
#                   PAUSE Example
#
# What this script example does:
# Create a PAUSE stream on the port to suppress a specific traffic
# class of the TX port traffic to a target fraction of the
# port speed.
#
# To suppress a specific traffic class of the TX port traffic to a
# target fraction of the port speed, the following formula is used:
#
# PAUSE_fps = PortSpeed_bps/512/Quanta * (1-TargetFraction)
#
# e.g. if the port speed is 800Gbps, the quanta is 65535, and the
# target fraction is 40%, the PAUSE frames per second is
# 100_000_000_000/512/65535 * (1-0.4) = 14305 fps.
#
################################################################

import asyncio
import sys
from pathlib import Path

from xoa_driver import enums, modules
from xoa_driver.hlfuncs import mgmt
from xoa_driver.misc import Hex

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.70"
USERNAME = "pause_pfc"
PORT = "2/0"
PRIO = 7  # Class 7, valid when USE_PFC is True
QUANTA = 65535  # Valid range: 0~65535
TARGET_FRACTION = 0.4  # Suppress the incoming traffic to 40% of the port speed
USE_PFC = False  # True to use PFC, False to use PAUSE
PFC_LOG_FILE = "pfc.log"
PAUSE_LOG_FILE = "pause.log"


async def pfc(chassis: str, username: str, port_str: str, prio: int, quanta: int, target_fraction: float) -> None:
    # Connect to the tester. The connection is terminated when the block exits.
    async with connect(chassis, username) as tester_obj:
        module_obj = tester_obj.modules.obtain(int(port_str.split("/")[0]))
        if isinstance(module_obj, modules.E100ChimeraModule):
            return None  # commands which used in this example are not supported by Chimera Module

        # Forcibly reserve and reset the port.
        port_obj = await mgmt.obtain_port_by_id(tester=tester_obj, port_id=port_str)
        await mgmt.reserve_ports(ports=[port_obj], reset=True)
        await asyncio.sleep(1)

        resp = await port_obj.net_config.mac.address.get()
        port_macaddress = resp.mac_address

        # get the port speed
        resp = await port_obj.speed.current.get()
        port_speed = resp.port_speed * 1_000_000
        print(f"Port speed: {port_speed} bps")

        # Calculate the PFC frames per second
        pfc_pps = int(port_speed / 512 / quanta * (1 - target_fraction))

        # Create and config a PFC stream
        stream_obj = await port_obj.streams.create()
        eth_str = f"0180c2000001{port_macaddress}8808"
        macpfc = MACControlPFC()
        macpfc.class_enable_list[7 - prio] = True
        macpfc.class_quanta_list[7 - prio] = quanta
        await stream_obj.payload.content.set(payload_type=enums.PayloadType.PATTERN, hex_data=Hex("00"))
        await stream_obj.packet.length.set(length_type=enums.LengthType.FIXED, min_val=64, max_val=64)
        await stream_obj.packet.header.protocol.set(
            segments=[enums.ProtocolOption.ETHERNET, enums.ProtocolOption.MACCTRLPFC]
        )
        await stream_obj.packet.header.data.set(hex_data=Hex(eth_str + str(macpfc)))
        await stream_obj.rate.pps.set(stream_rate_pps=pfc_pps)
        await stream_obj.enable.set_on()

        # Release the port.
        await mgmt.release_ports(ports=[port_obj])


async def pause(chassis: str, username: str, port_str: str, quanta: int, target_fraction: float) -> None:
    # Connect to the tester. The connection is terminated when the block exits.
    async with connect(chassis, username) as tester_obj:
        module_obj = tester_obj.modules.obtain(int(port_str.split("/")[0]))
        if isinstance(module_obj, modules.E100ChimeraModule):
            return None  # commands which used in this example are not supported by Chimera Module

        # Forcibly reserve and reset the port.
        port_obj = await mgmt.obtain_port_by_id(tester=tester_obj, port_id=port_str)
        await mgmt.reserve_ports(ports=[port_obj], reset=True)
        await asyncio.sleep(1)

        resp = await port_obj.net_config.mac.address.get()
        port_macaddress = resp.mac_address

        # get the port speed
        resp = await port_obj.speed.current.get()
        port_speed = resp.port_speed * 1_000_000
        print(f"Port speed: {port_speed} bps")

        # Calculate the PAUSE frames per second
        pause_pps = int(port_speed / 512 / quanta * (1 - target_fraction))

        # Create and config a PAUSE stream
        stream_obj = await port_obj.streams.create()
        eth_str = f"0180c2000001{port_macaddress}8808"
        macpause = MACControlPAUSE()
        await stream_obj.payload.content.set(payload_type=enums.PayloadType.PATTERN, hex_data=Hex("00"))
        await stream_obj.packet.length.set(length_type=enums.LengthType.FIXED, min_val=64, max_val=64)
        await stream_obj.packet.header.protocol.set(
            segments=[enums.ProtocolOption.ETHERNET, enums.ProtocolOption.MACCTRL]
        )
        await stream_obj.packet.header.data.set(hex_data=Hex(eth_str + str(macpause)))
        await stream_obj.rate.pps.set(stream_rate_pps=pause_pps)
        await stream_obj.enable.set_on()

        # Release the port.
        await mgmt.release_ports(ports=[port_obj])


# ---------------------------
# helpers
# ---------------------------
class MACControlPFC:
    opcode: str = "0101"
    class_enable_list: list[bool] = [False] * 8
    class_quanta_list: list[int] = [65535] * 8

    def __str__(self):
        _opcode: str = self.opcode
        _class_enable_vector_str: str = "".join([str(int(x)) for x in self.class_enable_list])
        _class_enable_vector_int: int = int(_class_enable_vector_str, 2)
        _class_enable_vector = "{:02X}".format(_class_enable_vector_int)
        _reserved: str = "00"
        _class_quanta_list: str = "".join([f"{x:04x}" for x in self.class_quanta_list])
        return f"{_opcode}{_reserved}{_class_enable_vector}{_class_quanta_list}".upper()


class MACControlPAUSE:
    opcode: str = "0001"
    quanta: int = 65535

    def __str__(self):
        _opcode: str = self.opcode
        _quanta: str = f"{self.quanta:04x}"
        return f"{_opcode}{_quanta}".upper()


async def main() -> None:
    setup_logging(log_file=PFC_LOG_FILE if USE_PFC else PAUSE_LOG_FILE)
    if USE_PFC:
        await pfc(
            chassis=CHASSIS_IP,
            username=USERNAME,
            port_str=PORT,
            prio=PRIO,
            quanta=QUANTA,
            target_fraction=TARGET_FRACTION,
        )
    else:
        await pause(
            chassis=CHASSIS_IP, username=USERNAME, port_str=PORT, quanta=QUANTA, target_fraction=TARGET_FRACTION
        )


if __name__ == "__main__":
    asyncio.run(main())
