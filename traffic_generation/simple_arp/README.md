# Simple ARP

Two small examples for ARP on an L2-3 port: `gratuitous_arp.py` sends a gratuitous ARP request stream for a few seconds, and `simple_arp_table.py` enables ARP/ping reply on a port and configures its ARP table. Both scripts skip Chimera modules.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `gratuitous_arp.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port to send the ARP packets on, as `"module/port"` |
| `ARP_FPS` | ARP packet rate in frames per second |
| `DURATION` | How long to send the ARP packets, in seconds |

Edit the constants at the top of `simple_arp_table.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port to configure the ARP table on, as `"module/port"` |

## Run

```bash
pip install -r requirements.txt
python gratuitous_arp.py
python simple_arp_table.py
```
