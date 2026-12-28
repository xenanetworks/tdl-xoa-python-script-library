# Stream Modifier

Shows how to add, reconfigure and remove modifiers on a stream's packet header. The script creates one stream on a port, adds one modifier, then two, then reduces back to one, and finally removes all modifiers. Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `modifier.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `PORT` | Port (`"module/port"`) that gets the stream and modifiers |

## Run

```bash
pip install -r requirements.txt
python modifier.py
```
