# Chassis Uptime

Connects to a chassis, prints its version and model, then polls the chassis system uptime once per interval and appends each sample to a CSV file until you stop the script (Ctrl+C).

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `chassis_uptime.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on |
| `FILENAME` | CSV file the uptime samples are written to |
| `LOG_FILE` | Log file |
| `POLL_INTERVAL` | Seconds between uptime samples |

## Run

```bash
pip install -r requirements.txt
python chassis_uptime.py
```
