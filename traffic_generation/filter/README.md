# Port Filter

Shows how to configure a filter on an RX port (a VLAN match term combined with a frame length term) and how to read the filtered traffic statistics while a VLAN 100 stream is sent from a TX port. Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `filter.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `TX_PORT` | Port (`"module/port"`) that sends the VLAN stream |
| `RX_PORT` | Port (`"module/port"`) that has the filter |
| `STATS_SAMPLES` | Number of 1-second statistics samples to print |

## Run

```bash
pip install -r requirements.txt
python filter.py
```
