# RoCEv2 Emulation

Configures a port to emulate a RoCEv2 flow, either an RC SEND or a UD SEND, over IPv4 or IPv6. The stream uses a modifier on the BTH packet sequence number and custom data fields (CDF) to set the first/middle/last opcodes of the flow. The RoCEv2 header classes (`IB`, `BTH`, ...) are in the local `headers.py`.

The `port_configs` folder contains ready-made port configuration files (`.xpc`) for RoCEv2 emulation and impairment that can be loaded in XenaManager.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L2-3 modules (Chimera modules are not supported)

## Configuration

Edit the constants at the top of `roce2_emulate.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port to configure, as `"module/port"` |
| `FRAME_SIZE_BYTES` | Frame size on the wire including the FCS |
| `FRAMES_PER_ROCEV2_FLOW` | Number of frames in a flow, including the first, middle and last |
| `FLOW_REPEAT` | Number of repetitions of the flow; 0 repeats it over and over |
| `RATE_PERCENT` | Traffic rate as a fraction (0.4 = 40%) |
| `SRC_MAC` / `DST_MAC` | Source and destination MAC addresses |
| `IP_VERSION` | `"ipv4"` or `"ipv6"` |
| `SRC_IP` / `DST_IP` | Source and destination IP addresses |
| `RDMA_OP` | `"RC_SEND"` or `"UD_SEND"` |
| `RC_SEND_DST_QP` | Destination queue pair for RC SEND |
| `UD_SEND_SRC_QP` / `UD_SEND_DST_QP` | Source and destination queue pairs for UD SEND |
| `UD_SEND_Q_KEY` | Q_Key for UD SEND |
| `DELAY_AFTER_RESET` | Seconds to wait after the port reset |

The log is written to `rc_send.log` or `ud_send.log` depending on `RDMA_OP`.

## Run

```bash
pip install -r requirements.txt
python roce2_emulate.py
```
