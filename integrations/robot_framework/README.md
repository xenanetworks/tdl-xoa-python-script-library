# Robot Framework Library

Shows how to build a [Robot Framework](https://robotframework.org/) keyword library on top of tdl-xoa-driver.
The driver API is async, so `XOARobot.py` uses `xoa_driver.hlfuncs.async_to_sync.XenaAsyncToSyncBridge` to call it from Robot's synchronous keywords.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- robotframework

## Files

| File | Description |
|---|---|
| `XOARobot.py` | Keyword library: `Connect Chassis`, `Reserve Chassis`, `Disconnect Chassis`, `Reserve Module`, `Release Module`, `Reserve Port`, `Reset Port`, `Release Port`, `Get Port Description` |
| `test.robot` | Example test suite using the library |

## Configuration

Edit the `*** Variables ***` section of `test.robot`:

| Variable | Description |
|---|---|
| `${CHASSIS}` | Chassis IP address |
| `${PORT}` | Port to use, in `module/port` format |

## Run

```bash
pip install -r requirements.txt
robot test.robot
```
