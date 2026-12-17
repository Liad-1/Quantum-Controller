"""Read/write wrappers for the instruments in LabMicroScope.cfg (Nikon TE2000 on COM4).

The instrument classes now live in app/hardware/microscope.py (shared with the
GUI's Microscope page); this script re-exports them for interactive use.

Usage (from this folder):
    from instruments import connect
    scope = connect()
    scope["Nosepiece"].write(label="Position-2")
    print(scope["Focus"].read())
"""

import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from app.hardware.microscope import (  # noqa: E402,F401
    DEFAULT_CONFIG, INSTRUMENTS, LAMP_VOLTAGE_RANGE, FilterBlock, Focus, Instrument, Lamp,
    Nosepiece, OpticalPath, PerfectFocus, PFSOffset, SerialPort, StateDevice, TE2000Hub,
    UniblitzShutter, ZStage, connect)
