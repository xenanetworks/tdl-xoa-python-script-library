# TDL XOA Python Script Example Library

> [!IMPORTANT]
> The ``xoa-driver`` package has been discontinued and is replaced by ``tdl-xoa-driver``.
> Run ``pip uninstall xoa-driver`` and then ``pip install tdl-xoa-driver``. Imports and functions are unchanged, so your scripts keep working as they are.

## Introduction

This repository contains example scripts for [tdl-xoa-driver](https://pypi.org/project/tdl-xoa-driver/), the Python API for Teledyne LeCroy Xena testers.

Read the [TDL XOA Driver User Doc](https://docs.xenanetworks.com/projects/tdl-xoa-driver/).

### Requirements

* **Python >= 3.11**
* **tdl-xoa-driver >= 1.13.0** (except the [legacy test suites](#test-suites))

### Repository layout

Examples are grouped by category. Every example folder contains:

* one or more Python scripts with a **`# CONFIGURATION`** block of constants at the top (chassis IP, username, ports, ...) and a `main()` entry point
* `requirements.txt`, the example's dependencies
* `README.md`, which covers what the example does, its configuration and how to run it

To run an example:

```bash
git clone https://github.com/xenanetworks/tdl-xoa-python-script-library.git
cd tdl-xoa-python-script-library/getting_started/quick_start
pip install -r requirements.txt     # use pip3 on Linux/macOS if needed
# edit the CONFIGURATION constants in quick_start.py
python quick_start.py
```

### Shared helpers (`xoa_common`)

[xoa_common](xoa_common) holds the code the examples share:

* `connect()`: connect to a tester; the session ends when the `async with` block exits
* `reserved_ports()`: obtain, reserve and reset ports. On exit it releases the ports it reserved, even if an error happens during the block or while reserving. Ports you had already reserved are left reserved.
* `setup_logging()`: console and file logging

The examples find `xoa_common` by walking up from their own location, so you can run them from a clone with `python <script>.py`. Nothing extra needs to be installed. If you copy a single example elsewhere, copy the `xoa_common` folder next to it.

## Examples

### Getting Started

* [quick_start](getting_started/quick_start): The basics: connect, reserve ports, configure a stream, run traffic and read statistics.
* [low_level_api](getting_started/low_level_api): How to use XOA's low-level API (`xoa_driver.lli`).
* [exception_handling](getting_started/exception_handling): How to handle bad status responses from the chassis server.
* [push_notification](getting_started/push_notification): How to use push notifications.
* [stream_sync](getting_started/stream_sync): Synchronize the streams already on a port to the script's client cache.
* [chassis_uptime](getting_started/chassis_uptime): Read the chassis system uptime.
* [port_capabilities](getting_started/port_capabilities): Read port capabilities to understand what a port can do.
* [config_io](getting_started/config_io): Save and load port and test case configuration.

### Traffic Generation

* [modifier](traffic_generation/modifier): Add modifiers to a stream.
* [filter](traffic_generation/filter): Add filters to a port.
* [header_builder](traffic_generation/header_builder): Build packet headers with the headers module.
* [dhcp_stream](traffic_generation/dhcp_stream): Create a DHCP stream.
* [ip_fragmented](traffic_generation/ip_fragmented): Emulate IP fragmentation.
* [tcp_handshake](traffic_generation/tcp_handshake): Emulate a TCP 3-way handshake.
* [pause_and_pfc](traffic_generation/pause_and_pfc): Create a PAUSE/PFC stream that throttles a traffic class to a target fraction of the port speed.
* [gps_tod](traffic_generation/gps_tod): Schedule traffic based on the time of day (ToD).
* [ip_streams_arp_ndp_table](traffic_generation/ip_streams_arp_ndp_table): Fill a port's ARP/NDP table from the IP streams configured on it.
* [simple_arp](traffic_generation/simple_arp): Gratuitous ARP and a simple ARP table.
* [pcap_replay_capture](traffic_generation/pcap_replay_capture): Replay frames from a pcap and capture traffic into another pcap file.
* [l1_bit_rate](traffic_generation/l1_bit_rate): Convert the L2 traffic bit rate into the L1 bit rate.
* [rocev2](traffic_generation/rocev2): Emulate a RoCEv2 flow for AI performance tests.
* [oran_dos](traffic_generation/oran_dos): DoS attack emulation for O-RAN.
* [dhcp_server_dhcp_client](traffic_generation/dhcp_server_dhcp_client): Run DHCPv4 server and client sessions on tester ports.

### Statistics

* [collect_live_statistics](statistics/collect_live_statistics): Query real-time statistics in separate async tasks.
* [fec_stats_csv](statistics/fec_stats_csv): Query FEC error counters and save them to a CSV file.
* [fec_codeword_err_dist_plotting](statistics/fec_codeword_err_dist_plotting): Plot the FEC codeword error distribution (log10) in real time for all ports on a module.
* [live_plot](statistics/live_plot): Live plotting of port statistics.
* [prbs_ber_stats](statistics/prbs_ber_stats): Start PRBS and read PRBS BER statistics.
* [signal_integrity_plot](statistics/signal_integrity_plot): Read the signal integrity view on a Z800 Freya port and plot it.
* [los_mon](statistics/los_mon): Monitor the transceiver's latched RX LOS flags.

### Physical Layer and Transceivers

* [freya_tx_tap_tuning](physical_layer/freya_tx_tap_tuning): Set and get TX taps in three formats (Z800 Freya).
* [edun_tx_eq_tuning](physical_layer/edun_tx_eq_tuning): Set TX equalizer taps (Z1608 Edun).
* [thor_ppm_anlt_stream](physical_layer/thor_ppm_anlt_stream): Media configuration, PPM sweep, AN/LT and streams on Z400 Thor modules.
* [anlt_to_trafficgen](physical_layer/anlt_to_trafficgen): Go from AN/LT to traffic generation (Z800 Freya).
* [xcvr_access](physical_layer/xcvr_access): Transceiver read and write access.
* [thor_xcvr_seq_access](physical_layer/thor_xcvr_seq_access): Transceiver sequential access (Z400 Thor).

### Test Suites

* [anlt_test_methodology](test_suites/anlt_test_methodology): Auto-negotiation and link training test methodology (separate project).
* [cpom](test_suites/cpom): Cable performance optimization: PRBS-based BER testing to tune RX output and TX input equalization (separate project).
* [rfc2544](test_suites/rfc2544), [rfc2889](test_suites/rfc2889), [rfc3918](test_suites/rfc3918): Run RFC test configurations with tdl-xoa-core for GUI-less automation.

> [!NOTE]
> The RFC test suites are **legacy**. They depend on `tdl-xoa-core`/`tdl-xoa-converter`, are pinned to older tdl-xoa-driver releases, and are not covered by lint/CI. Install them in a separate virtual environment.

### Layer 4-7

* [l47_vulcan_tcp_udp](l47/l47_vulcan_tcp_udp): TCP and UDP test cases on Vulcan testers, using both the high-level and the low-level interface.

### Integrations

* [robot_framework](integrations/robot_framework): Build a Robot Framework keyword library on tdl-xoa-driver. It uses `XenaAsyncToSyncBridge` (`xoa_driver.hlfuncs.async_to_sync`) to call the async API from synchronous code.
* [cli_py3_wrapper](integrations/cli_py3_wrapper): CLI wrapper for Python >= 3.11, plus a script example.
* [cli_wrappers](integrations/cli_wrappers): CLI wrappers for other languages, such as Java, Tcl, Perl, Ruby and Bash.

## Contributing

Lint, format and the example checks run in CI ([.github/workflows/lint.yml](.github/workflows/lint.yml)). To run them locally:

```bash
pip install ruff==0.17.8 tdl-xoa-driver==1.13.0
ruff check . && ruff format --check .
python tools/check_examples.py   # offline check that examples use APIs that exist in the installed driver
python -m unittest discover -s tests   # offline tests for xoa_common
```

New examples should follow the existing layout: a `# CONFIGURATION` block, `main()` guarded by `if __name__ == "__main__":`, the `xoa_common` helpers, `requirements.txt` and `README.md`.
