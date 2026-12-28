# TCP Handshake

Shows how to emulate a TCP 3-way handshake (SYN, SYN-ACK, ACK) between a client port and a server port by sending single packets built with the header builder in `xoa_driver.hlfuncs.headers`. Optionally, the packets can be saved to a pcap file with scapy (see the commented lines at the end of the example function). Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0, scapy (only for the optional pcap export)

## Configuration

Edit the constants at the top of `tcp_handshake.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `CLIENT_PORT` | Client port (`"module/port"`) |
| `SERVER_PORT` | Server port (`"module/port"`) |
| `CLIENT_MAC` | Client MAC address |
| `SERVER_MAC` | Server MAC address |
| `CLIENT_IP` | Client IPv4 address |
| `SERVER_IP` | Server IPv4 address |
| `S_PORT` | TCP source port number |
| `D_PORT` | TCP destination port number |

## Run

```bash
pip install -r requirements.txt
python tcp_handshake.py
```
