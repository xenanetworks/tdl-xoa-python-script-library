# DHCP Server and DHCP Client

This example contains two scripts, `dhcp_server_main.py` and `dhcp_client_main.py`. As their names indicate, they use `tdl-xoa-driver` to run a DHCPv4 server and DHCPv4 client sessions on Teledyne LeCroy Xena ports. The DHCP logic is in the `dhcp_core` package; packets are sent with the port's single-packet transmit and received through the port capturer.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- scapy >= 2.6.1, loguru >= 0.7.0
- Supported hardware: L2-3 ports (Chimera modules are not supported)

## Configuration

### DHCP server

Edit the constants at the top of `dhcp_server_main.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the port |
| `PASSWORD` | Chassis password |
| `PORT` | Port that runs the DHCP server, as `"module/port"` |

Then configure the DHCP server itself in the `dhcp_config` function:

```python
configuration = DHCPServerConfiguration()
configuration.debug = lambda msg: print(msg)
configuration.network = "192.168.0.0"
configuration.broadcast_address = "192.168.255.255"
configuration.subnet_mask = "255.255.0.0"
configuration.server_identifier = "192.168.10.1"
configuration.ip_address_lease_time = 600
# configuration.router = ["192.168.0.1"]
# configuration.domain_name_server = ["8.8.8.8", "4.2.2.4"]
```

The server runs until it is stopped (Ctrl+C).

### DHCP client

Edit the constants at the top of `dhcp_client_main.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the port |
| `PASSWORD` | Chassis password |
| `PORT` | Port that runs the DHCP clients, as `"module/port"` |
| `BASE_MAC` | Base MAC address. For each request, the first 3 bytes are used as the fixed part and the last 3 bytes are generated randomly |
| `NUM_REQUESTS` | Number of DHCP requests sent to the DHCP server |
| `NUM_RETRIES` | How many times each request is retried if no response arrives before the timeout |
| `TIMEOUT_MSEC` | How long to wait for a response, in milliseconds, before it counts as a failure |

These are passed to `DhcpClient.get_dhcp_addresses()`, which returns four values: an error code, a dictionary of `{MAC address: DhcpSession}`, the number of successes and the number of failures. Each `DhcpSession` holds the DHCP information, including the offered IP address, broadcast address, netmask, router address and lease time. For example, with the default values the client uses `04:F4:BF` as the base MAC address and sends 100 DHCP requests to acquire 100 IP addresses:

```python
dhcp_handler = DhcpClient(port_obj)
ret_error, address_dict, num_success, num_faliure = await dhcp_handler.get_dhcp_addresses(
    "04:F4:BF:00:00:00", 100, 3, 3000
)
if ret_error == DhcpClient.Error.Success:
    print("The DHCP process ran Successfully")
    print(f"Number of Success: {num_success}, Number of Failure: {num_faliure}")
else:
    print("Failed to run the DHCP process")

for src_mac, dhcp_session in address_dict.items():
    print(f"{src_mac} -> {dhcp_session.offered_ip_addr}")
```

## Run

```bash
pip install -r requirements.txt
python dhcp_server_main.py
python dhcp_client_main.py
```
