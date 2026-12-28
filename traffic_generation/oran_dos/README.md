# O-RAN DoS Attack

Two examples that generate volumetric DoS attack traffic against an O-RAN system: `s_plane_ptp_dos_attack.py` floods the S-Plane with PTP messages and `c_plane_ecpri_dos_attack.py` floods the C-Plane with eCPRI messages. The port is configured either from an `.xpc` file (`ptp_dos.xpc` / `ecpri_dos.xpc`) or natively in Python. See [test_setup.md](test_setup.md) for the test description, setup and expected results.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L2-3 modules (Chimera modules are not supported)

## Configuration

Edit the constants at the top of `s_plane_ptp_dos_attack.py` and `c_plane_ecpri_dos_attack.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to reserve the port |
| `PORT` | Port that sends the attack traffic, as `"module/port"` |
| `XPC_MODE` | `True` to load the port configuration from `XPC_FILENAME`, `False` to configure the stream in Python |
| `DURATION` | Attack duration, in seconds |
| `XPC_FILENAME` | Port configuration file to load in XPC mode |

## Run

```bash
pip install -r requirements.txt
python s_plane_ptp_dos_attack.py
python c_plane_ecpri_dos_attack.py
```
