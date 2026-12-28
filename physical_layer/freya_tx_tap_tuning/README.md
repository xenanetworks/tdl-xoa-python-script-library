# Z800 Freya TX Tap Tuning

Shows how to adjust the TX tap values of a serdes lane on a Z800 Freya port in three ways: native (unitless) values, mV/dB levels, and IEEE coefficients. After each write, the taps are read back in all three representations, because changing one updates the other two.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: Z800 Freya modules

## Configuration

Edit the constants at the top of `freya_tx_tap_tuning.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username for the tester session |
| `PORT` | Port to tune, as `"module/port"` |
| `SERDES` | Serdes lane index on the port |

## Run

```bash
pip install -r requirements.txt
python freya_tx_tap_tuning.py
```
