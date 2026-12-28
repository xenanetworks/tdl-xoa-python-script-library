# PAUSE and PFC

Shows how to create a PAUSE (IEEE 802.3x) or PFC (IEEE 802.1Qbb) stream on a port to suppress the traffic of the link partner, or one of its traffic classes, to a target fraction of the port speed. The stream rate is calculated as:

```
fps = PortSpeed_bps / 512 / Quanta * (1 - TargetFraction)
```

A quanta is the time required to transmit 512 bits at the port speed. Chimera modules are skipped.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0

## Configuration

Edit the constants at the top of `pause_and_pfc.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on to the chassis |
| `PORT` | Port (`"module/port"`) that sends the PAUSE/PFC frames |
| `PRIO` | PFC traffic class (0-7), used when `USE_PFC` is `True` |
| `QUANTA` | Pause quanta (0-65535) |
| `TARGET_FRACTION` | Target fraction of the port speed, e.g. `0.4` for 40% |
| `USE_PFC` | `True` to send PFC frames, `False` to send PAUSE frames |
| `PFC_LOG_FILE` | Log file used in PFC mode |
| `PAUSE_LOG_FILE` | Log file used in PAUSE mode |

## Run

```bash
pip install -r requirements.txt
python pause_and_pfc.py
```
