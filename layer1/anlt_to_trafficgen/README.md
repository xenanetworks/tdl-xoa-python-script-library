# Z800 Freya - From AN/LT into Traffic Generation

Shows how to configure and start auto-negotiation and link training (AN/LT) on a Z800 Freya port, wait for AN_GOOD and successful link training on all serdes lanes, then stop AN/LT and create a single link flap. AN/LT is aborted if either step times out.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: Z800 Freya modules

## Configuration

Edit the constants at the top of `anlt_to_trafficgen.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username for the tester session |
| `TCP_PORT` | Chassis TCP port (default 22606) |
| `PASSWORD` | Chassis password |
| `PRINT_COMMUNICATION_TRACE` | Log the raw command traffic to the tester |
| `TEST_PORT` | Port to use, as `"module/port"` |

The log is appended to `anlt_to_trafficgen.log`.

## Run

```bash
pip install -r requirements.txt
python anlt_to_trafficgen.py
```
