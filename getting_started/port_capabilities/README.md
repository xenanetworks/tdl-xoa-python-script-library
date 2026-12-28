# Port Capabilities

Reads a port's capabilities twice: as JSON with `capabilities_ext` and as an object with `capabilities` (for example maximum streams and maximum packet rate), and logs them.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `port_capabilities.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on |
| `PORT` | Port, as `module/port` |
| `LOG_FILE` | Log file |

## Run

```bash
pip install -r requirements.txt
python port_capabilities.py
```
