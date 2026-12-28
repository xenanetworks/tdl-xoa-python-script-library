# Header Builder

Shows how to build stream packet headers with the header builder in `xoa_driver.hlfuncs.headers`. One script builds an Ethernet/IPv4/TCP stream, the other an Ethernet/IPv4/UDP stream, on a single port. Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `build_tcp_stream.py` or `build_udp_stream.py` (both scripts use the same constants):

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `PORT` | Port (`"module/port"`) that gets the stream |
| `FRAME_SIZE_BYTES` | Frame size on the wire, including FCS |
| `FRAME_COUNT` | Port packet limit |
| `TRAFFIC_RATE_FPS` | Traffic rate in frames per second (used only if you switch to FPS rate control) |
| `TRAFFIC_RATE_PERCENT` | Port traffic rate as a fraction in ppm (1,000,000 = 100%) |
| `SHOULD_BURST` | Use burst TX mode instead of sequential |
| `BURST_SIZE_FRAMES` | Burst size in frames |
| `INTER_BURST_GAP_BYTES` | Inter-burst gap in bytes |
| `INTRA_BURST_GAP_BYTES` | Inter-frame gap within a burst in bytes |

## Run

```bash
pip install -r requirements.txt
python build_tcp_stream.py
python build_udp_stream.py
```
