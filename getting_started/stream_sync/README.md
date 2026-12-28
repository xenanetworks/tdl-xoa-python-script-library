# Stream Sync

Streams created on a port stay there until they are removed or the port is reset. This example reserves a port without resetting it and calls `streams.server_sync()` so the Python port object picks up the streams that already exist on the tester, then logs each stream's comment.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L23 modules (Chimera is not supported)

## Configuration

Edit the constants at the top of `stream_sync.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on and reserve resources |
| `PORT` | Port, as `module/port` |

## Run

```bash
pip install -r requirements.txt
python stream_sync.py
```
