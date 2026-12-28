# Low-Level API

Shows the low-level interface (`xoa_driver.lli`), which sends raw CLI-style commands through a `TransportationHandler` instead of using tester/module/port objects. It reserves a port, puts it in loopback, creates a stream, runs traffic and prints the stream TX and TPLD RX statistics.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `low_level_api.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve resources |
| `PASSWORD` | Chassis password |
| `TCP_PORT` | Chassis TCP port |
| `PORT_ID` | Port, as `module/port` |
| `STREAM_ID` | Index of the stream to create |
| `TPLD_ID` | Test payload ID of the stream |
| `TRAFFIC_DURATION` | Seconds to run traffic |

## Run

```bash
pip install -r requirements.txt
python low_level_api.py
```
