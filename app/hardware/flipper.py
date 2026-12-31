"""
Thorlabs flipper mirrors (motorized filter flip mounts: MFF101, MFF102 and the
older MFF002) over USB, through pylablib.

    mirrors = FlipperMirrors()
    for mirror in mirrors.scan():         # finds and connects all of them
        print(mirror.serial, mirror.position)
    mirrors.move("37012174", 1)           # returns at once, the mirror takes ~0.5 s
    mirrors.read()                        # position None and moving until it arrives
    mirrors.close()                       # the mirrors stay where they are

Positions are 0 and 1, as in pylablib (Thorlabs' Kinesis program calls them 1
and 2). Connecting and reading never move a mirror.

Windows needs Thorlabs' USB driver, which is installed with Kinesis. Only one
program can use a mirror at a time, so Kinesis must be closed.
See tests/manual/FlipperMirror/flipper_demo.py for a small window of its own.
"""

import re
import sys
import time
import warnings
from contextlib import contextmanager
from dataclasses import dataclass
from types import ModuleType

from app.hardware.ports import list_ports

USB_VID_PID = ("0403", "FAF0")  # shared by all of Thorlabs' motion controllers;
SERIAL_PREFIX = "37"            # the serial number says which kind it is
SIMULATED = ("Simulated 1", "Simulated 2")

MOVE_TIMEOUT_S = 5.0  # the slowest transit time that can be set is 2.8 s
AT_0, AT_1 = 0x01, 0x02  # status bits: at the low / high end


@dataclass(frozen=True)
class MirrorState:
    serial: str
    model: str = ""
    connected: bool = False
    position: int | None = None  # 0, 1 or None: between them
    moving: bool = False         # on its way after a move()
    problem: str = ""


def serial_on(port):
    """The serial number of the flipper mirror on a Port, or None if it is not one."""
    serial = re.search(rf"[\\+]({SERIAL_PREFIX}\d{{6}})", port.hardware_id)
    return serial[1] if serial and port.usb_id == USB_VID_PID else None


def find_flippers():
    """The serial numbers of the flipper mirrors plugged in, from what Windows
    knows: nothing is sent to them. Also of those another program is using."""
    return sorted({serial_on(port) for port in list_ports()} - {None})


class _Nothing:
    """Whatever is taken from it, or called on it, is itself."""

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return self

    def __call__(self, *_args, **_kwargs):
        return self


@contextmanager
def without_numba():
    """pylablib can't be imported without numba, but only its image and filter
    functions use it. An empty stand-in saves loading it, and the installed app
    from containing it (over 100 MB, see tools/QuantumController.spec)."""
    if "numba" in sys.modules:  # really in use by something else
        yield
        return
    stand_in = ModuleType("numba")
    nothing = _Nothing()
    stand_in.__getattr__ = lambda name: getattr(nothing, name)  # type: ignore[method-assign]
    sys.modules["numba"] = stand_in
    try:
        yield
    finally:
        del sys.modules["numba"]


def open_mff(serial):
    """pylablib's driver for one flipper, or a simulated one."""
    if serial in SIMULATED:
        return SimulatedMFF()
    # pylablib imports PyQt5 if it can, even for its device drivers. Two versions
    # of Qt don't belong in one program, so that import is made to fail.
    sys.modules.setdefault("PyQt5", None)  # type: ignore[arg-type]
    with without_numba():
        from pylablib.devices.Thorlabs.kinesis import MFF

    # It expects an MFF101 or MFF102 behind these serial numbers
    warnings.filterwarnings("ignore", message="model number MFF")
    return MFF(serial)


class Flipper:
    """One connected mirror."""

    def __init__(self, serial):
        self.serial = serial
        self.device = open_mff(serial)
        try:
            self.model = self.device.get_device_info().model_no
        except Exception:
            self.device.close()
            raise
        self._target, self._deadline = None, 0.0
        self._problem = ""

    def move(self, position):
        """Start moving to `position` (0 or 1); read() tells when it is there."""
        if position not in (0, 1):
            raise ValueError(f"position must be 0 or 1, got {position}")
        self.device.move_to_state(position)
        self._target, self._deadline = position, time.monotonic() + MOVE_TIMEOUT_S
        self._problem = ""

    def read(self):
        status = self.device.get_status_n()
        position = 0 if status & AT_0 else 1 if status & AT_1 else None
        if self._target is not None:
            if position == self._target:
                self._target = None
            elif time.monotonic() > self._deadline:
                self._problem = (f"Did not reach position {self._target} in "
                                 f"{MOVE_TIMEOUT_S:g} s. Is something blocking it?")
                self._target = None
            else:
                position = None  # it still reports the old one just after a move()
        return MirrorState(self.serial, self.model, True, position,
                           self._target is not None, self._problem)

    def close(self):
        self.device.close()


class FlipperMirrors:
    """All the mirrors plugged into this PC. Every method talks to them, so call
    them from one thread at a time. The lists are of MirrorState, one per mirror."""

    def __init__(self, simulated=False):
        """simulated: add two simulated mirrors to the ones found."""
        self._extra = SIMULATED if simulated else ()
        self._open = {}    # serial -> Flipper
        self._failed = {}  # serial -> MirrorState: plugged in but not usable

    def scan(self):
        """Look for mirrors: connect the new ones, try the failed ones again and
        forget those unplugged. The connected ones stay connected."""
        serials = [*find_flippers(), *self._extra]
        for serial in set(self._open) - set(serials):
            self._drop(serial)
        self._failed = {}
        for serial in serials:
            if serial not in self._open:
                try:
                    self._open[serial] = Flipper(serial)
                except Exception as err:
                    self._failed[serial] = MirrorState(serial, problem=(
                        f"Could not connect: {err or type(err).__name__}. Close Kinesis if it is "
                        "open, check that its USB driver is installed, and scan again."))
        return self.read()

    def read(self):
        states = []
        for serial, flipper in list(self._open.items()):
            try:
                states.append(flipper.read())
            except Exception as err:
                self._lost(serial, err)
        return sorted([*states, *self._failed.values()], key=lambda state: state.serial)

    def move(self, serial, position):
        """Start moving one mirror."""
        if serial in self._open:
            try:
                self._open[serial].move(position)
            except Exception as err:
                self._lost(serial, err)
        return self.read()

    def close(self):
        """Free the mirrors; they stay where they are."""
        for serial in list(self._open):
            self._drop(serial)

    def _lost(self, serial, err):
        model = self._open[serial].model
        self._drop(serial)
        self._failed[serial] = MirrorState(serial, model, problem=(
            f"Stopped answering: {err or type(err).__name__}. Check its cable and power, "
            "and scan again."))

    def _drop(self, serial):
        try:
            self._open.pop(serial).close()
        except Exception:
            pass  # unplugged: there is nothing left to free


class SimulatedMFF:
    """Stands in for pylablib's MFF: no hardware, takes 0.5 s to flip."""

    TRANSIT_S = 0.5

    class _Info:
        model_no = "no hardware"

    def __init__(self):
        self._state, self._arrives = 0, 0.0

    def get_device_info(self):
        return self._Info

    def get_status_n(self):
        if time.monotonic() < self._arrives:
            return 0x10  # moving
        return AT_1 if self._state else AT_0

    def move_to_state(self, state):
        if state != self._state:
            self._state, self._arrives = state, time.monotonic() + self.TRANSIT_S

    def close(self):
        pass
