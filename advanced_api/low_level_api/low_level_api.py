################################################################
#
#                   XOA LOW-LEVEL API
#
# This script shows you how to use the low-level API
#
# What this script example does:
# 1. Connect and log on to a chassis with the low-level API
# 2. Reserve a port and put it in loopback mode
# 3. Create a stream and run traffic for 5 seconds
# 4. Collect stream TX and TPLD RX statistics
# 5. Release the port and log off
#
################################################################

import asyncio
import sys
from pathlib import Path

from xoa_driver import enums, utils
from xoa_driver.lli import TransportationHandler, establish_connection
from xoa_driver.lli import commands as cmd

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "demo.xenanetworks.com"
USERNAME = "lli_example"
PASSWORD = "xena"
TCP_PORT = 22606
PORT_ID = "0/0"
STREAM_ID = 0
TPLD_ID = 0
TRAFFIC_DURATION = 5  # seconds


async def low_level_api(
    chassis: str, username: str, password: str, tcp_port: int, port_id: str, stream_id: int, tpld_id: int, duration: int
) -> None:
    # Connect to chassis
    handler = TransportationHandler(enable_logging=False)
    await establish_connection(handler, host=chassis, port=tcp_port)
    await utils.apply(
        cmd.C_LOGON(handler).set(password),
        cmd.C_OWNER(handler).set(username),
    )

    # module id and port id
    _mid = int(port_id.split("/")[0])
    _pid = int(port_id.split("/")[1])

    # Reserve port
    resp = await cmd.P_RESERVATION(handler, _mid, _pid).get()
    if resp.status == enums.ReservedStatus.RESERVED_BY_OTHER:
        await cmd.P_RESERVATION(handler, _mid, _pid).set(enums.ReservedAction.RELINQUISH)
    if resp.status == enums.ReservedStatus.RESERVED_BY_YOU:
        await cmd.P_RESERVATION(handler, _mid, _pid).set(enums.ReservedAction.RELEASE)
    await cmd.P_RESERVATION(handler, _mid, _pid).set(enums.ReservedAction.RESERVE)

    # Set comment for port
    await cmd.P_COMMENT(handler, _mid, _pid).set(comment="My Port")

    # Set port into loopback mode, so the traffic sent on the port is looped back to itself
    await cmd.P_LOOPBACK(handler, _mid, _pid).set(loopback=enums.LoopbackMode.TXOFF2RX)

    # Create a stream on port
    await cmd.PS_CREATE(handler, _mid, _pid, stream_id).set()

    # Set packet length for the stream to 1000 bytes
    await cmd.PS_PACKETLENGTH(handler, _mid, _pid, stream_id).set(
        length_type=enums.LengthType.FIXED, min_val=1000, max_val=1000
    )

    # Set test payload identifier for the stream
    await cmd.PS_TPLDID(handler, _mid, _pid, stream_id).set(test_payload_identifier=tpld_id)

    # Clear stats
    await cmd.PT_CLEAR(handler, _mid, _pid).set()
    await cmd.PR_CLEAR(handler, _mid, _pid).set()

    # Start traffic on port
    await cmd.P_TRAFFIC(
        handler,
        _mid,
        _pid,
    ).set(on_off=enums.StartOrStop.START)

    # Wait for some time to let the traffic flow
    await asyncio.sleep(duration)

    # Stop traffic on port
    await cmd.P_TRAFFIC(
        handler,
        _mid,
        _pid,
    ).set(on_off=enums.StartOrStop.STOP)

    # Collect stream Tx traffic statistics
    resp = await cmd.PT_STREAM(handler, _mid, _pid, stream_id).get()
    print(resp)

    # Collect stream Rx traffic statistics
    resp = await cmd.PR_TPLDTRAFFIC(handler, _mid, _pid, tpld_id).get()
    print(resp)

    # Release port
    await cmd.P_RESERVATION(handler, _mid, _pid).set(enums.ReservedAction.RELEASE)

    # Log off and close connection
    await cmd.C_LOGOFF(handler).set()
    handler.close()


async def main() -> None:
    setup_logging(log_file=None)
    await low_level_api(
        chassis=CHASSIS_IP,
        username=USERNAME,
        password=PASSWORD,
        tcp_port=TCP_PORT,
        port_id=PORT_ID,
        stream_id=STREAM_ID,
        tpld_id=TPLD_ID,
        duration=TRAFFIC_DURATION,
    )


if __name__ == "__main__":
    asyncio.run(main())
