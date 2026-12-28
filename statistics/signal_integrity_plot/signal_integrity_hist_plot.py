################################################################
#
#              SIGNAL INTEGRITY HISTOGRAM PLOTTING
#
# What this script example does:
# 1. Connect to a tester
# 2. Reserve a port.
# 3. Collecting SIV data from all 8 lanes
# 4. Plot the live histogram
#
################################################################

import asyncio
import logging
import math
import sys
from collections import deque
from pathlib import Path

import matplotlib.pyplot as plt
from xoa_driver import enums, modules, utils
from xoa_driver.hlfuncs import mgmt

sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))
from xoa_common import connect, reserved_ports, setup_logging  # noqa: E402

# ---------------------------
# CONFIGURATION
# ---------------------------
CHASSIS_IP = "10.165.136.60"
USERNAME = "xoa"
PORT = "6/0"
FIGURE_TITLE = "Z800 Freya Signal Integrity Histogram Plot"
DENSITY = 1  # how many batches of siv data to show on the plot. A higher density means more data and slower plotting.
LANES = [0, 1, 2, 3, 4, 5, 6, 7]  # select lanes to display, ranging from 0 to 7
PLOTTING_INTERVAL = 1  # plots refreshed every n second
PLOTTING_DURATION = 120  # number of seconds for plotting
LOG_FILE = "siv_plot.log"


async def siv_plot(
    chassis: str,
    username: str,
    port_str: str,
    figure_title: str,
    density: int,
    plotting_interval: int,
    plotting_duration: int,
    lanes: list[int],
) -> None:
    # disable matplotlib.font_manager logging
    logging.getLogger("matplotlib.font_manager").disabled = True

    # remove duplicates and sort list
    lanes = list(set(lanes))
    lanes.sort()

    async with connect(chassis, username) as tester:
        logging.info("#####################################################################")
        logging.info(f"Chassis:                 {chassis}")
        logging.info(f"Username:                {username}")
        logging.info(f"Port:                    {port_str}")
        logging.info(f"Lanes:                   {lanes}")
        logging.info(f"Figure Title:            {figure_title}")
        logging.info(f" Data Density:            {density}")
        logging.info(f" Plot Refresh Interval:   {plotting_interval} s")
        logging.info(f" Plot Duration:           {plotting_duration} s")
        logging.info("#####################################################################")

        # Access module on the tester
        _mid = int(port_str.split("/")[0])
        module_obj = tester.modules.obtain(_mid)

        if not isinstance(module_obj, modules.Z800FreyaModule):
            logging.info(f"Module {_mid} is not Z800 Freya module. Abort.")
            return None

        # Forcibly reserve and reset the port. It is released when the block exits.
        await mgmt.release_modules(modules=[module_obj], should_release_ports=False)
        async with reserved_ports(tester, [port_str]) as (port_obj,):
            resp = await port_obj.capabilities.get()
            max_serdes = resp.serdes_count
            serdes_cnt_to_show = len(lanes)
            if max(lanes) > 7:
                logging.warning("Exceed max serdes index. Abort.")
                return None
            if serdes_cnt_to_show > max_serdes:
                logging.warning("Exceed max serdes count. Abort.")
                return None
            if serdes_cnt_to_show == 0:
                logging.warning("Nothing to show Abort.")
                return None

            # figure config
            plt.ion()
            fig = plt.figure(constrained_layout=True)
            fig.suptitle(f"{figure_title}\nChassis {chassis}, Port {port_str}, L={lanes}, D={density}")

            # grid spec
            if serdes_cnt_to_show == 1:
                gs = fig.add_gridspec(nrows=1, ncols=1)
            if serdes_cnt_to_show > 1:
                gs = fig.add_gridspec(nrows=math.ceil(serdes_cnt_to_show / 2), ncols=2)

            # add subplots
            siv_subplots = []
            for i in range(serdes_cnt_to_show):
                siv_subplots.append(fig.add_subplot(gs[i % gs.nrows, int(i / gs.nrows)]))  # type: ignore

            # data dequeue for each serdes lane. queue depth = density*2000
            INT_CNT_PER_DATA = 2000
            data_queue = []
            for _ in range(serdes_cnt_to_show):
                data_queue.append(deque((), maxlen=density * INT_CNT_PER_DATA))

            # set x and y label for each subplot
            for i in range(serdes_cnt_to_show):
                siv_subplots[i].set(xlabel="Value", ylabel=f"Lane {lanes[i]}")

            # group control commands for each serdes lane together to later send it as a command group.
            control_cmd_group = []
            for i in range(serdes_cnt_to_show):
                control_cmd_group.append(
                    port_obj.layer1.serdes[lanes[i]].siv.control.set(opcode=enums.Layer1Opcode.START_SCAN)
                )

            # get commands for each serdes lane together to later send it as a command group.
            get_cmd_group = []
            for i in range(serdes_cnt_to_show):
                get_cmd_group.append(port_obj.layer1.serdes[lanes[i]].siv.data.get())

            resp_group = ()
            plot_count = math.ceil(plotting_duration / plotting_interval)
            for _ in range(plot_count):
                await utils.apply(*control_cmd_group)
                while True:
                    # get responses from all lanes
                    resp_group = await utils.apply(*get_cmd_group)
                    result_flags = [x.result for x in resp_group]
                    if 0 in result_flags:
                        # if not all lanes are ready in data, query again.
                        continue
                    else:
                        for i in range(serdes_cnt_to_show):
                            siv_raw_levels = resp_group[i].value[0:12]
                            siv_raw_values = resp_group[i].value[12:]

                            # convert from 12 raw bytes into 6 signed int
                            siv_int_levels = []
                            for x in zip(siv_raw_levels[0::2], siv_raw_levels[1::2]):
                                siv_int_levels.append(int.from_bytes(bytes(x), byteorder="big", signed=True))
                            # Please note: only the first slicer data is used here.

                            # convert from 4000 bytes into 2000 signed int
                            siv_int_values = []
                            for x in zip(siv_raw_values[0::2], siv_raw_values[1::2]):
                                siv_int_values.append(int.from_bytes(bytes(x), byteorder="big", signed=True))
                            # put value data in queue
                            data_queue[i].extend(tuple(siv_int_values))

                            # siv data ranges from -64 to 63, thus 128 bins in total.
                            siv_subplots[i].cla()
                            siv_subplots[i].relim()
                            siv_subplots[i].autoscale_view()
                            siv_subplots[i].set(xlabel="Value", ylabel=f"Lane {lanes[i]}")
                            siv_subplots[i].hist(
                                x=[*data_queue[i]],
                                bins=128,
                                range=(-64, 63),
                                density=False,
                                color="blue",
                                orientation="horizontal",
                            )

                            # levels contains 6 values, 4 average pam4 levels and 2 slicers, (<p1> <p2> <p3> <m1> <m2> <m3>)
                            # add base slicer (this is always at 0)
                            y = 0
                            siv_subplots[i].axhline(y, color="black", linestyle="-", linewidth=0.5)
                            siv_subplots[i].text(siv_subplots[i].get_xlim()[1] + 0.1, y, f"base={y}", fontsize="small")
                            # add upper slicer <p2>
                            y = siv_int_levels[1]
                            siv_subplots[i].axhline(y, color="green", linestyle="dashed", linewidth=0.5)
                            siv_subplots[i].text(
                                siv_subplots[i].get_xlim()[1] + 0.1, y, f"slicer={y}", fontsize="small"
                            )
                            # add lower slicer <m2>
                            y = siv_int_levels[4]
                            siv_subplots[i].axhline(y, color="green", linestyle="dashed", linewidth=0.5)
                            siv_subplots[i].text(
                                siv_subplots[i].get_xlim()[1] + 0.1, y, f"slicer={y}", fontsize="small"
                            )
                            # add average level 3 <p3>
                            y = siv_int_levels[2]
                            siv_subplots[i].axhline(y, color="black", linestyle="dashed", linewidth=0.1)
                            siv_subplots[i].text(
                                siv_subplots[i].get_xlim()[1] + 0.1, y, f"level3={y}", fontsize="small"
                            )
                            # add average level 2 <p1>
                            y = siv_int_levels[0]
                            siv_subplots[i].axhline(y, color="black", linestyle="dashed", linewidth=0.1)
                            siv_subplots[i].text(
                                siv_subplots[i].get_xlim()[1] + 0.1, y, f"level2={y}", fontsize="small"
                            )
                            # add average level 1 <m3>
                            y = siv_int_levels[5]
                            siv_subplots[i].axhline(y, color="black", linestyle="dashed", linewidth=0.1)
                            siv_subplots[i].text(
                                siv_subplots[i].get_xlim()[1] + 0.1, y, f"levelayer1={y}", fontsize="small"
                            )
                            # add average level 0 <m1>
                            y = siv_int_levels[3]
                            siv_subplots[i].axhline(y, color="black", linestyle="dashed", linewidth=0.1)
                            siv_subplots[i].text(
                                siv_subplots[i].get_xlim()[1] + 0.1, y, f"level0={y}", fontsize="small"
                            )

                        plt.show()
                        plt.pause(plotting_interval)
                        break

        logging.info("Bye!")


async def main() -> None:
    setup_logging(log_file=LOG_FILE)
    await siv_plot(
        chassis=CHASSIS_IP,
        username=USERNAME,
        port_str=PORT,
        figure_title=FIGURE_TITLE,
        density=DENSITY,
        plotting_interval=PLOTTING_INTERVAL,
        plotting_duration=PLOTTING_DURATION,
        lanes=LANES,
    )


if __name__ == "__main__":
    asyncio.run(main())
