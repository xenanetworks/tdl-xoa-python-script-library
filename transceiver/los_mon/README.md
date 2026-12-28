# LOS Monitor

Reads the CMIS "Banks Supported" field of a port's transceiver and then continuously polls the Latched Rx LOS flags (page 11h, byte 147) of every bank, printing the per-lane flags. The port does not need to be reserved. The script runs until it is interrupted (Ctrl+C).

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: ports with a CMIS transceiver (not E100 Chimera)

## Configuration

Edit the constants at the top of `los_mon.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to log on |
| `PORT` | Port whose transceiver is monitored (`"module/port"`) |
| `POLL_INTERVAL` | Delay between polls, in seconds |
| `PAGE_LANE_SPECIFIC_OUTPUT_STATUS`, `BYTE_LOS_FLAG_RX`, `BYTE_LOS_FLAG_TX` | CMIS register addresses |

## Run

```bash
pip install -r requirements.txt
python los_mon.py
```
