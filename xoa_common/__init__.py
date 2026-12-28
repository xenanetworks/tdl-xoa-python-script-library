"""Shared helpers for the XOA example scripts.

The example scripts locate this package by walking up from their own location,
so they can be run directly with ``python <script>.py`` without installing anything::

    import sys
    from pathlib import Path

    sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if (p / "xoa_common").is_dir())))

    from xoa_common import connect, reserved_ports, setup_logging
"""

from xoa_common.helpers import (
    DEFAULT_PASSWORD,
    DEFAULT_TCP_PORT,
    connect,
    log_connection,
    reserved_ports,
    setup_logging,
)

__all__ = (
    "DEFAULT_PASSWORD",
    "DEFAULT_TCP_PORT",
    "connect",
    "log_connection",
    "reserved_ports",
    "setup_logging",
)
