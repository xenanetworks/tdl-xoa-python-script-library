# GPS Time of Day Traffic Start

Shows how to start preconfigured traffic on a set of ports at a given GMT time of day (ToD), using the chassis time and the traffic sync command. The precision is one second.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `gps_tod.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `PORT_LIST` | Ports (`"module/port"`) whose traffic should start |
| `TOD_GMT` | Start time in GMT, formatted as `"YYYY-MM-DD HH:MM:SS"` |
| `LOG_FILE` | Log file |

## Run

```bash
pip install -r requirements.txt
python gps_tod.py
```
