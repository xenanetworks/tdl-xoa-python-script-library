# FEC Statistics to CSV

Reserves and resets a port, enables FEC, clears the PCS counters and then, once per second, reads the FEC symbol error distribution (FEC blocks per number of symbol errors) and the FEC totals (codewords, corrected/uncorrectable codewords, pre/post-FEC BER). Each sample is logged and appended as a row to a CSV file. The script runs until it is interrupted (Ctrl+C).

`fec_stats.csv` in this folder is an example of the generated output.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: modules with FEC support (for example Z800 Freya, Z400 Thor, Z100 Loki). E100 Chimera and Z10 Odin are not supported.

## Configuration

Edit the constants at the top of `fec_stats.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port to monitor (`"module/port"`) |
| `CSV_FILE` | Output CSV file (overwritten on each run) |

## Run

```bash
pip install -r requirements.txt
python fec_stats.py
```

Output is logged to the console and appended to `test.log`.
