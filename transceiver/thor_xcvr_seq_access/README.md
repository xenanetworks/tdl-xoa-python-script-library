# Thor Transceiver Sequential Access

Shows how to do an I2C sequential write into a transceiver on a Z400 Thor port and read the value back.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: Z400 Thor modules

## Configuration

Edit the constants at the top of `thor_xcvr_seq_access.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username for the tester session |
| `PORT` | Port to use, as `"module/port"` |
| `PAGE_ADDRESS` | Transceiver page address |
| `REGISTER_ADDRESS` | Register address within the page |
| `DATA_HEX` | Data to write, as a hex string with an even number of characters |

## Run

```bash
pip install -r requirements.txt
python thor_xcvr_seq_access.py
```
