# PCAP Replay and Capture

Replays the packets of a pcap file one by one from one port and captures them on another port. The captured packets are saved into a new pcap file. [scapy](https://scapy.net/) is used to read and write the pcap files. Chimera modules are not supported.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- scapy >= 2.5.0

## Configuration

Edit the constants at the top of `pcap_replay_capture.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the ports |
| `REPLAY_PORT` | Port that replays the pcap packets, as `"module/port"` |
| `CAPTURE_PORT` | Port that captures the packets, as `"module/port"` |
| `PCAP_FILENAME` | pcap file to replay (`replay.pcap` is included) |
| `CAPTURED_FILENAME` | pcap file the captured packets are written to |
| `CAPTURE_WAIT` | Seconds to wait after the replay before stopping the capture |

## Run

```bash
pip install -r requirements.txt
python pcap_replay_capture.py
```
