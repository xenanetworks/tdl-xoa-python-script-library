# FEC Codeword Error Distribution Plot

Reserves and resets all ports on a module, enables FEC and plots the pre-FEC codeword error distribution (FEC blocks per number of symbol errors, log10 scale) for every port in real time with matplotlib, together with the pre-FEC BER. The plot is refreshed every `PLOTTING_INTERVAL` seconds for a total of `PLOTTING_DURATION` seconds.

![Example plot (fec_codeword_error_dist_example.png)](fec_codeword_error_dist_example.png)

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0, matplotlib, numpy
- Supported hardware: Z800 Freya, Z400 Thor or Z100 Loki modules

Use the GUI to configure the module media and port speed first. The script does not configure it.

## Configuration

Edit the constants at the top of `fec_codeword_err_dist_plotting.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `TCP_PORT` | Chassis TCP port (default 22606) |
| `USERNAME` | Username used to reserve the ports |
| `MODULE` | Module index; all ports on it are monitored |
| `FIGURE_TITLE` | Title of the figure |
| `PLOTTING_INTERVAL` | Plot refresh interval in seconds |
| `PLOTTING_DURATION` | Total plotting duration in seconds |
| `LOG_FILE` | Log file the output is appended to |
| `FEC_MODE` | FEC mode to enable (`ON` lets the port pick RS-FEC KR/KP; `FC_FEC` and `RS_FEC_INT` are alternatives) |

## Run

```bash
pip install -r requirements.txt
python fec_codeword_err_dist_plotting.py
```
