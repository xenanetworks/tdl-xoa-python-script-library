# Exception Handling

Three small examples of handling the exceptions a command can raise (for example `XmpStatusException` when a port does not support EEE):

- `ignore_exception.py` catches the exception with `try`/`except` and prints it.
- `suppress_exception.py` suppresses `XmpStatusException` with `contextlib.suppress` and continues.
- `show_exception_cmd_group.py` sends a group of commands with `asyncio.gather(..., return_exceptions=True)` so exceptions are returned in the results.

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: L23 modules (Chimera is not supported)

## Configuration

Each script has the same constants at the top:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | Chassis IP address or hostname |
| `USERNAME` | Username used to log on and reserve resources |
| `MODULE_ID` | Module to reserve |
| `PORT_ID` | Port on that module to send the commands to |

## Run

```bash
pip install -r requirements.txt
python ignore_exception.py
python suppress_exception.py
python show_exception_cmd_group.py
```
