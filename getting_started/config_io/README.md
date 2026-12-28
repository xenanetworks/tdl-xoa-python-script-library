# Config IO

Reserves two ports, loads a port configuration file (`test.xpc`) onto the first port with `hlfuncs.config_io`, then runs traffic on it for a while. Loading a whole test case file (`.xtc2`, for example `TestMe.xtc2`) with `load_testbed_config` is shown as a commented-out alternative. The ports are left reserved when the script ends.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L23 modules (Chimera is not supported)

## Configuration

Edit the constants at the top of `config_io.py`:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on and reserve resources |
| `PORT1` | Port the configuration is loaded onto, as `module/port` |
| `PORT2` | Second reserved port, as `module/port` |
| `TESTCASE_PATH` | Configuration file, relative to the script folder |
| `TRAFFIC_DURATION` | Seconds to run traffic |

## Run

```bash
pip install -r requirements.txt
python config_io.py
```
