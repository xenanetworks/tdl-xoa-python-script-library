# IP Fragmentation

Shows how to emulate IP fragmentation on a stream. Two modifiers are placed on the IPv4 header: one on the More Fragments flag and one on the Fragment Offset field, so consecutive frames look like the fragments of one IP datagram. Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `ip_fragmented.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `PORT` | Port (`"module/port"`) that gets the stream |
| `IP_DATA_TOTAL` | Total IP data size in bytes. Must be divisible by `IP_FRAGMENTS`, and each fragment must be a multiple of 8 bytes |
| `IP_FRAGMENTS` | Number of fragments |
| `TRAFFIC_RATE_FPS` | Traffic rate in frames per second (used only if you switch to FPS rate control) |
| `TRAFFIC_RATE_PERCENT` | Port traffic rate as a fraction in ppm (1,000,000 = 100%) |

## Run

```bash
pip install -r requirements.txt
python ip_fragmented.py
```
