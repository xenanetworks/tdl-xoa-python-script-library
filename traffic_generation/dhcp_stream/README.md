# DHCP Stream

Shows how to configure a DHCPv4 Discover stream (Ethernet/IPv4/UDP/DHCPv4 with options) on a port using the header builder in `xoa_driver.hlfuncs.headers`. Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `dhcp_stream.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `TX_PORT` | Port (`"module/port"`) that gets the DHCP stream |

## Run

```bash
pip install -r requirements.txt
python dhcp_stream.py
```
