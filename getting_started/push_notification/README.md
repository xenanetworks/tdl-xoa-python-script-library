# Push Notification

Subscribes to a port's receive sync change event with `on_receive_sync_change` and logs every change, with its timestamp and the time since the previous change, to a CSV file. The script runs until you stop it (Ctrl+C).

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `push_notification.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on |
| `PORT` | Port to monitor, as `module/port` |
| `CSV_FILENAME` | CSV file the sync events are written to |
| `LOG_FILE` | Log file |

## Run

```bash
pip install -r requirements.txt
python push_notification.py
```
