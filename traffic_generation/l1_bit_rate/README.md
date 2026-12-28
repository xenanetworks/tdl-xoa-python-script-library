# L1 Bit Rate

Sends a 100% rate stream from a TX port to an RX port and calculates the L1 bit rate from the L2 traffic statistics, together with the rate in percent of the effective port speed.

The commands only return L2 statistics (bits per second and frames per second). The L1 bit rate is calculated as:

* TX side: `l1_bit_per_sec = l2_fps * (interframe_gap + frame_size) * 8`
* RX side: `l1_bit_per_sec = l2_fps * interframe_gap * 8 + l2_bit_per_sec`

> Note: The inter-frame gap on the TX and RX sides must be the same, otherwise the calculated L1 bps values will be different.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L2-3 modules (Chimera modules are not supported)

## Configuration

Edit the constants at the top of `l1_bit_rate.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the ports |
| `TX_PORT` | TX port, as `"module/port"` |
| `RX_PORT` | RX port, as `"module/port"` |
| `FIXED_PACKET_SIZE_BYTE` | Fixed frame size of the stream, in bytes |
| `STATS_ITERATIONS` | Number of 1-second statistics samples to read |

## Run

```bash
pip install -r requirements.txt
python l1_bit_rate.py
```
