# PRBS BER Statistics

Reserves and resets two ports, configures PRBS-13 (inverted, PHY line, per-second statistics) on both, enables PRBS on all serdes of the first port and then prints per-second PRBS lock, bit count, error count and bit error rate for each serdes of the second port. PRBS is switched off at the end.

There are two variants of the same example:

- `prbs_ber_stats_freya.py` for Z800 Freya modules
- `prbs_ber_stats_thor_loki.py` for Z400 Thor / Z100 Loki modules

## Requirements

- Python >= 3.11
- tdl-xoa-driver >= 1.13.0
- Supported hardware: Z800 Freya (`prbs_ber_stats_freya.py`), Z400 Thor (`prbs_ber_stats_thor_loki.py`)

## Configuration

Edit the constants at the top of each script:

| Constant | Description |
|---|---|
| `CHASSIS_IP` | IP address or hostname of the chassis |
| `USERNAME` | Username used to reserve the ports |
| `PORT1` | PRBS transmitting port (`"module/port"`) |
| `PORT2` | PRBS receiving port (`"module/port"`) |
| `DURATION` | Number of one-second samples to collect |

## Run

```bash
pip install -r requirements.txt
python prbs_ber_stats_freya.py
python prbs_ber_stats_thor_loki.py
```
