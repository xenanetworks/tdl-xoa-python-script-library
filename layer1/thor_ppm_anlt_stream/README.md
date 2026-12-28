# Thor PPM, ANLT & Stream

Shows how to configure Z400 Thor modules end to end: module media and port speed, timing source and local clock adjustment (PPM), FEC and AN/LT per port, and IP streams per port. It then runs traffic, reads port-level TX/RX counters and frees the modules and ports.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: Z400 Thor modules

## Configuration

Edit the constants at the top of `thor_ppm_anlt_eth.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username for the tester session |
| `TRAFFIC_DURATION` | Traffic duration in seconds |
| `COOL_DOWN` | Wait after stopping traffic before reading counters, in seconds |
| `CONFIG_DATA` | Per-module media, clock, port (FEC, AN/LT) and stream configuration |

## Run

```bash
pip install -r requirements.txt
python thor_ppm_anlt_eth.py
```
