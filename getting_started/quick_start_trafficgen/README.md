# Quick Start: Traffic Generation

Connects to a tester, reserves a TX and an RX port, configures the TX port and a VLAN/IPv4 stream, runs traffic for 5 seconds and then logs port, stream and TPLD statistics (traffic, latency, jitter and errors).

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L23 modules (Chimera is not supported)

## Configuration

Edit the constants at the top of `quick_start_trafficgen.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on and reserve resources |
| `PORT1` | TX port, as `module/port` |
| `PORT2` | RX port, as `module/port` |

## Run

```bash
pip install -r requirements.txt
python quick_start_trafficgen.py
```
