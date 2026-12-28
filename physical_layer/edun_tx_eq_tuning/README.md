# Z1608 Edun TX Tap Tuning

Shows how to set the TX equalizer (FFE) tap values of a serdes lane on a Z1608 Edun port using native values. The script checks the tap values against the allowed ranges before writing them.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: Z1608 Edun modules

## Configuration

Edit the constants at the top of `edun_tx_eq_tuning.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username for the tester session |
| `PORT` | Port to tune, as `"module/port"` |
| `SERDES` | Serdes lane index on the port |
| `TCP_PORT` | Chassis TCP port (default 22606) |
| `PASSWORD` | Chassis password |

The tap values (`pre3`, `pre2`, `pre`, `main`, `post`, `post2`) are set inside `edun_tx_tune()`.

## Run

```bash
pip install -r requirements.txt
python edun_tx_eq_tuning.py
```
