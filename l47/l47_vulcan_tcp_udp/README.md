# L47 Vulcan TCP/UDP

## Description
Usage of xoa_driver can be processed in 2 ways, via `High-Level interface` where we have wrapping of identifiers management and commands alignment, auto session handling, etc. `Low-Level interface` where users can have access to raw commands but at the same time need to take care of mapping and validation of possibility of usage of those commands under different equipment type, as well as periodically sending the keep-alive message.

Examples are placed in:
1) Example of High-Level interface - is placed at `./high_level_interface`
2) Example of Low-Level interface - is placed at `./low_level_interface`

`xoa_driver` - examples cover the TCP and UDP TestCases of the original CLI-based scripts (since removed from this repository). Compared to the original code, 2 operational bugs were fixed:
1) Not properly stopping port traffic, for stop port traffic need to change state at first to STOPPED, after to OFF
2) Not closing the connection after the test was done which is not allowing to run another test case under the same script but on different socket connections with the same owner name.

## Script
`HLI - (High-Level interface)` and `LLI - (Low-Level interface)` - are using the same program structure, for simplifying comparison. 
```mermaid
graph TD;
example_module-->framework;
framework-->config.py;
framework-->l47test.py;
framework-->test_port.py;

example_module-->scenarios;
scenarios-->fetch_func.py;
scenarios-->tcp.py;
scenarios-->udp.py;

example_module-->factory_tcp.py;
example_module-->factory_udp.py;
```
`framework` - General resources management which is the same for all TestCases.

`scenarios` - Implementation of different TestCases.

`factory_<name>` - the factory of different TestCases.

> Based on this example can be the extended implementation of TestCase by using a `builder` which will allow composing multiple test scenarios as one big TestCase.


# Configuration
Settings are read from environment variables or from a `.env` file in the current directory.
Copy [.env.example](.env.example) to `.env` and adjust the chassis address, ports and traffic parameters.

# Running
```shell
pip install -r requirements.txt
cp .env.example .env
python main.py
```
Requirements: Python >= 3.11 and tdl-xoa-driver >= 1.13.0. `main.py` runs the TCP scenario through both the high-level and the low-level interface and prints the elapsed time of each.
