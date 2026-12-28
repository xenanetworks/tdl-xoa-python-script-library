# IPv4/IPv6 Stream Pairs and ARP/NDP Table

Configures two ports with a stream each (A to B and B to A) whose MAC addresses, IP addresses and L4 ports are incremented by modifiers to emulate many IP pairs, and fills the ARP and NDP tables of the ports so that they match the IP stream pairs. The ports are left reserved and configured when the script ends.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L2-3 ports that support at least 6 modifiers per stream (Chimera modules are not supported)

## Configuration

Edit the constants at the top of `ip_streams_arp_ndp_table.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the ports |
| `PORT_A` / `PORT_B` | The two ports, as `"module/port"` |
| `PORT_A_IPV4_BASE` / `PORT_B_IPV4_BASE` | First IPv4 address on each side |
| `PORT_A_IPV6_BASE` / `PORT_B_IPV6_BASE` | First IPv6 address on each side |
| `PORT_A_MAC_BASE` / `PORT_B_MAC_BASE` | First MAC address on each side |
| `IP_PAIRS` | Number of IP pairs (stream modifier range and ARP/NDP table size) |
| `FRAME_SIZE_BYTES` | Fixed frame size, in bytes |
| `STREAM_PPS` | Stream rate |
| `TX_PKT_LIMIT` | Port TX packet limit |
| `L3_PROTO` | `"ipv4"` or `"ipv6"` |
| `L4_PROTO` | `"tcp"` or `"udp"` |

## Run

```bash
pip install -r requirements.txt
python ip_streams_arp_ndp_table.py
```
