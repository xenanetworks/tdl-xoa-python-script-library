# Signal Integrity Plot

Reserves and resets a Z800 Freya port, repeatedly captures signal integrity (SIV) data from the selected serdes lanes and plots it live with matplotlib, including the PAM4 average levels and slicers.

- `signal_integrity_hist_plot.py` plots a histogram of the sample values.
- `signal_integrity_sample_plot.py` plots the raw sample values.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0, matplotlib
- Supported hardware: Z800 Freya

## Configuration

Edit the constants at the top of each script:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port to capture from (`"module/port"`) |
| `FIGURE_TITLE` | Title of the figure |
| `DENSITY` | Number of SIV data batches shown per plot. Higher means more data and slower plotting |
| `LANES` | Serdes lanes to display (0-7) |
| `PLOTTING_INTERVAL` | Plot refresh interval in seconds |
| `PLOTTING_DURATION` | Total plotting duration in seconds |
| `LOG_FILE` | Log file the output is appended to |

## Run

```bash
pip install -r requirements.txt
python signal_integrity_hist_plot.py
python signal_integrity_sample_plot.py
```
