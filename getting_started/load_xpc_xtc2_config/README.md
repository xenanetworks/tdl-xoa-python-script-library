# Load XPC / XTC2 Configuration

By default, the script reserves two ports, loads the `.xpc` port configuration (`test.xpc`) onto the first port using `hlfuncs.config_io`, then runs traffic on that port. Loading the `.xtc2` test case (`TestMe.xtc2`) with `load_testbed_config` is shown as a commented-out alternative. The ports are left reserved when the script ends.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L23 modules (Chimera is not supported)

## Configuration

Edit the constants at the top of `load_xpc_xtc2_config.py`:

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
python load_xpc_xtc2_config.py
```
