# Transceiver Access

Shows how to access a transceiver on a port: read its temperature, and read and write registers using single I2C access, MII access, sequential I2C access and sequential access with a bank address.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: any L23 module except Chimera

## Configuration

Edit the constants at the top of `xcvr_access.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username for the tester session |
| `PORT` | Port to use, as `"module/port"` |
| `RESET_WAIT_SECONDS` | Wait after resetting the port, in seconds |

## Run

```bash
pip install -r requirements.txt
python xcvr_access.py
```
