# Live Plotting

Live plotting of port statistics with matplotlib, plus a helper that ramps traffic up and down so there is something to watch.

- `live_plot.py` reserves and resets a port, reads the description of a filter configured on the port and plots the filter's received packet count over a sliding window.
- `live_plots.py` reserves two TX ports and one RX port (without reset) and plots, for each TX port, the TX rate and received PFC count, together with the ECN 11 and ECN 10 filter counters on the RX port.
- `inc_dec_ctrl.py` reserves two TX ports with pre-configured streams, enables the first `MIN` streams and suppresses the rest, starts traffic and then repeatedly enables and suppresses the streams between `MIN` and `MAX` one by one. It runs until interrupted and leaves the ports reserved with traffic running. Use it together with `live_plots.py`.

Streams and filters must be configured on the ports beforehand (for example in XenaManager). The scripts sync them from the chassis.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0, matplotlib
- Supported hardware: any L23 module except E100 Chimera and Z10 Odin

## Configuration

`live_plot.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port with the filter (`"module/port"`) |
| `DURATION` | Number of plot updates |
| `FILTER_IDX` | Index of the filter to plot |
| `WINDOW_SIZE` | Number of samples shown in the sliding window |
| `PLOTTING_INTERVAL` | Plot refresh interval in seconds |

`live_plots.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the ports |
| `TX_PORT_1`, `TX_PORT_2` | TX ports (`"module/port"`) |
| `RX_PORT` | RX port with the ECN filters (`"module/port"`) |
| `DURATION` | Number of plot updates |
| `ECN11_FILTER_IDX`, `ECN10_FILTER_IDX` | Filter indices on the RX port |
| `WINDOW_SIZE` | Number of samples shown in the sliding window |
| `PLOTTING_INTERVAL` | Plot refresh interval in seconds |
| `LOG_FILE` | Log file the output is appended to |
| `FIGURE_TITLE` | Title of the figure |

`inc_dec_ctrl.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the ports |
| `TX_PORT_1`, `TX_PORT_2` | TX ports (`"module/port"`) |
| `TX_PORT_1_MIN`, `TX_PORT_1_MAX` | Stream index range ramped on TX port 1 (equal values mean no ramping) |
| `TX_PORT_2_MIN`, `TX_PORT_2_MAX` | Stream index range ramped on TX port 2 |
| `INTERVAL` | Seconds between enabling/suppressing each stream |
| `LOG_FILE` | Log file the output is appended to |

## Run

```bash
pip install -r requirements.txt
python live_plot.py
python live_plots.py
python inc_dec_ctrl.py
```
