# Traffic & Live Statistics

Reserves two ports, creates one VLAN stream on each (TPLD 0 and 1), runs bidirectional traffic and logs the TX/RX byte and packet counters every second. When the traffic duration has elapsed it stops traffic and reports the frame loss in each direction.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: any L23 module except E100 Chimera

## Configuration

Edit the constants at the top of `collect_statistics.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the ports |
| `PORT1` | First port (`"module/port"`) |
| `PORT2` | Second port (`"module/port"`) |
| `TRAFFIC_DURATION` | How long traffic runs and statistics are collected, in seconds |

## Run

```bash
pip install -r requirements.txt
python collect_statistics.py
```

Output is logged to the console and appended to `test.log`.
