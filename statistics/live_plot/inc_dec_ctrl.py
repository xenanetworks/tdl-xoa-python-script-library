################################################################
#
#                   INCREMENT / DECREMENT STREAM CONTROL
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve two TX ports. Must not be Chimera or Odin.
# 3. Sync the streams from chassis to script
# 4. Enable the first N streams and suppress the rest on each port
# 5. Start traffic on both ports
# 6. Periodically enable and then suppress streams one by one between MIN and MAX
#    to ramp the traffic up and down (runs until interrupted, e.g. to drive live_plots.py)
#
################################################################

import asyncio
import logging
import sys
from pathlib import Path

from xoa_driver import modules, ports
from xoa_driver.hlfuncs import mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.60"
USERNAME = "xoa"
TX_PORT_1 = "3/0"
TX_PORT_1_MIN = 50
TX_PORT_1_MAX = 50
TX_PORT_2 = "3/1"
TX_PORT_2_MIN = 50
TX_PORT_2_MAX = 60
INTERVAL = 2.0
LOG_FILE = "inc_dec_ctrl.log"


async def inc_dec_background_task(
        port: ports.GenericL23Port,
        min: int,
        max: int,
        interval: float,
    ) -> None:
        
        while True:
            if min != max:
                for i in range(min, max):
                    s = port.streams.obtain(i)
                    logging.info(f"Enable stream {s.idx} on port {port.kind.module_id}/{port.kind.port_id}")
                    await s.enable.set_on()
                    await asyncio.sleep(interval)
                    
                for i in reversed(range(min, max)):
                    s = port.streams.obtain(i)
                    logging.info(f"Enable stream {s.idx} on port {port.kind.module_id}/{port.kind.port_id}")
                    await s.enable.set_suppress()
                    await asyncio.sleep(interval)
            else:
                await asyncio.sleep(interval)

#---------------------------
# inc_dec_ctrl
#---------------------------
async def inc_dec_ctrl(
        chassis: str,
        username: str,
        tx_port_str_1: str,
        tx_port_1_min: int,
        tx_port_1_max: int,
        tx_port_2_min: int,
        tx_port_2_max: int,
        tx_port_str_2: str,
        interval: float) -> None:
    # Establish connection to a Valkyrie tester using Python context manager
    # The connection will be automatically terminated when it is out of the block
    async with connect(chassis, username) as tester:
        logging.info("#####################################################################")
        logging.info(f"TX Port 1:               {tx_port_str_1}")
        logging.info(f"TX Port 2:               {tx_port_str_2}")
        logging.info("#####################################################################")

        # Access module on the tester
        _mid_tx_1 = int(tx_port_str_1.split("/")[0])
        _pid_tx_1 = int(tx_port_str_1.split("/")[1])
        tx_module_obj_1 = tester.modules.obtain(_mid_tx_1)
        _mid_tx_2 = int(tx_port_str_2.split("/")[0])
        _pid_tx_2 = int(tx_port_str_2.split("/")[1])
        tx_module_obj_2 = tester.modules.obtain(_mid_tx_2)
        
        if isinstance(tx_module_obj_1, modules.E100ChimeraModule) or isinstance(tx_module_obj_1, modules.Z10OdinModule):
            logging.info(f"Module {_mid_tx_1} must not be Chimera or Odin")
            return None
        
        if isinstance(tx_module_obj_2, modules.E100ChimeraModule) or isinstance(tx_module_obj_2, modules.Z10OdinModule):
            logging.info(f"Module {_mid_tx_2} must not be Chimera or Odin")
            return None

        # Get the ports
        tx_port_obj_1 = tx_module_obj_1.ports.obtain(_pid_tx_1)
        tx_port_obj_2 = tx_module_obj_2.ports.obtain(_pid_tx_2)

        # Forcibly reserve the port
        await mgmt.release_modules(modules=[tx_module_obj_1, tx_module_obj_2], should_release_ports=False)
        await mgmt.reserve_ports(ports=[tx_port_obj_1, tx_port_obj_2])

        await tx_port_obj_1.traffic.state.set_stop()
        await tx_port_obj_2.traffic.state.set_stop()

        # Sync the filters from chassis to script
        await asyncio.sleep(1)
        await tx_port_obj_1.streams.server_sync()
        await tx_port_obj_2.streams.server_sync()

        if tx_port_1_min > len(tx_port_obj_1.streams) or tx_port_1_max > len(tx_port_obj_1.streams):
            logging.warning(f"Start/End for Port {tx_port_str_1} must be <= 100")
            return None
        if tx_port_2_min > len(tx_port_obj_2.streams) or tx_port_2_max > len(tx_port_obj_2.streams):
            logging.warning(f"Start/End for Port {tx_port_str_1} must be <= 100")
            return None

        logging.info(f"Enable {tx_port_1_min} streams on Port {tx_port_str_1}")
        for i in range(tx_port_1_min):
            s = tx_port_obj_1.streams.obtain(i)
            await s.enable.set_on()
        logging.info(f"Suppress {len(tx_port_obj_1.streams)-tx_port_1_min} streams on Port {tx_port_str_1}")
        for i in range(tx_port_1_min, len(tx_port_obj_1.streams)):
            s = tx_port_obj_1.streams.obtain(i)
            await s.enable.set_suppress()
        await asyncio.sleep(1)
        logging.info(f"Enable {tx_port_2_min} streams on Port {tx_port_str_2}")
        for i in range(tx_port_2_min):
            s = tx_port_obj_2.streams.obtain(i)
            await s.enable.set_on()
        logging.info(f"Suppress {len(tx_port_obj_2.streams)-tx_port_2_min} streams on Port {tx_port_str_2}")    
        for i in range(tx_port_2_min, len(tx_port_obj_2.streams)):
            s = tx_port_obj_2.streams.obtain(i)
            await s.enable.set_suppress()
        await asyncio.sleep(1)

        logging.info(f"Start traffic on Port {tx_port_str_1}")
        await tx_port_obj_1.traffic.state.set_start()
        logging.info(f"Start traffic on Port {tx_port_str_2}")
        await tx_port_obj_2.traffic.state.set_start()

        # The background tasks run until the script is interrupted.
        # The ports are intentionally left reserved with traffic running.
        await asyncio.gather(
            inc_dec_background_task(tx_port_obj_1, tx_port_1_min, tx_port_1_max, interval),
            inc_dec_background_task(tx_port_obj_2, tx_port_2_min, tx_port_2_max, interval),
        )


async def main() -> None:
    setup_logging(log_file=LOG_FILE)
    await inc_dec_ctrl(
        chassis=CHASSIS_IP,
        username=USERNAME,
        tx_port_str_1=TX_PORT_1,
        tx_port_1_min=TX_PORT_1_MIN,
        tx_port_1_max=TX_PORT_1_MAX,
        tx_port_str_2=TX_PORT_2,
        tx_port_2_min=TX_PORT_2_MIN,
        tx_port_2_max=TX_PORT_2_MAX,
        interval=INTERVAL,
        )


if __name__ == "__main__":
    asyncio.run(main())
