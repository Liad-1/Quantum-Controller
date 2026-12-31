"""
Nikon TE2000 microscope, and the Uniblitz shutter's VCM-D1 driver, through
Micro-Manager, shared by the GUI's
Microscope page and the scripts in tests/MicroScope-Testing.

    scope = open_microscope()                  # loads LabMicroScope.cfg
    scope.failed                               # {label: error} for devices that did not load
    scope["Nosepiece"].write(label="Position-2")
    scope["Focus"].read()                      # {property: value, ...}
    scope.close()                              # unloads all devices, frees the COM ports

Every instrument has read(), which returns all its properties as a dict.
Writable instruments also have write(), which checks every argument first and
raises ValueError/TypeError without touching the hardware if any is invalid.
Every write blocks until the device has finished moving.

open_microscope() loads the config one device at a time (load_config), so a
device that fails to load or initialize is left out and reported in
scope.failed instead of failing the whole connection, as Micro-Manager's own
loadSystemConfiguration() does. It also does not wait for every device to be
idle, so a device that stays busy (e.g. Perfect Focus searching) does not
block the connection.

The microscope's COM port is found by asking each RS-232 port for the version of a
Nikon controller (find_microscope). The shutter's is SHUTTER_PORT: its driver never
answers, and takes every byte as a command (the E of the question would switch its
AUX output), so that port is never asked.
"""

import math
import os
import re
import threading
import time

import pymmcore
from pymmcore_plus import CMMCorePlus, DeviceType, find_micromanager

from app.config import FOCUS_Z_RANGE, MM_CONFIG, MM_PATH, SHUTTER_PORT
from app.hardware.ports import list_ports
from app.settings import WHERE

DEFAULT_CONFIG = MM_CONFIG

# The 100 W halogen lamp of the TE2000 runs at up to 12 V. Used only if the
# adapter does not report its own limits for the Voltage property.
LAMP_VOLTAGE_RANGE = (0.0, 12.0)

# The Uniblitz VCM-D1 shutter driver's rear octal switch (0-7), or None to
# send global commands, which every VCM-D1 on the port obeys.
VCM_D1_ADDRESS = None
# Wait after the last shutter command before its port is closed, so the byte still
# gets out (it takes 1 ms at 9600 baud; the driver never confirms it)
SHUTTER_SEND_S = 0.05

# The question for the microscope's version, and how a Nikon controller answers: "a"
# or, as the lab's does, "n" (not accepted) and the same command. It took 60 ms.
VERSION_QUESTION, VERSION_ANSWER = "rVEN", re.compile(r"[ano]VEN")
VERSION_TIMEOUT_MS = 500
NO_MICROSCOPE = "No COM port answered as a Nikon TE2000. Is it switched on?"

# Hold this while creating a Micro-Manager core and while loading or unloading
# devices, in any core. The app has two (this one and the pE-4000's, coolled.py),
# on different threads, and both load the SerialManager driver: doing that at the
# same time corrupts memory and closes the app without an error. Locking only
# some of these steps still crashes now and then.
DRIVER_LOCK = threading.RLock()


# ---------------------------------------------------------------- Micro-Manager

def find_mm(mm_path: str | None = None) -> str:
    """Return the Micro-Manager install folder: mm_path if given, otherwise auto-detected."""
    path = mm_path or find_micromanager()
    if not path or not os.path.isdir(path):
        raise FileNotFoundError("Micro-Manager install not found; pass --mm-path "
                                f"(or set MM_PATH in {WHERE}).")
    return path


def new_core(mm_path: str) -> CMMCorePlus:
    """A headless Micro-Manager core that finds its device adapters in mm_path."""
    with DRIVER_LOCK:
        # Vendor SDK DLLs often live next to the adapters, so Windows must be able to find them.
        os.environ["PATH"] = mm_path + os.pathsep + os.environ.get("PATH", "")
        # Given the folder, the core doesn't search for an installed Micro-Manager
        return CMMCorePlus(mm_path=mm_path)


def unload_all(core) -> None:
    """Unload every device of the core, which frees its COM ports."""
    with DRIVER_LOCK:
        core.unloadAllDevices()


def serial_core(port: str, baud: str, answer_timeout_ms: int, mm_path: str | None = None):
    """A plain pymmcore core with only SerialManager's `port` open (8N1)."""
    path = find_mm(mm_path or MM_PATH)
    with DRIVER_LOCK:  # another core may be loading at the same time
        os.environ["PATH"] = path + os.pathsep + os.environ.get("PATH", "")
        core = pymmcore.CMMCore()
        core.setDeviceAdapterSearchPaths([path])
        core.loadDevice(port, "SerialManager", port)
    try:
        for prop, value in {"BaudRate": baud, "DataBits": "8", "Parity": "None",
                            "StopBits": "1", "Handshaking": "Off",
                            "AnswerTimeout": str(answer_timeout_ms)}.items():
            core.setProperty(port, prop, value)
        core.initializeDevice(port)
    except Exception:
        unload_all(core)
        raise
    return core


def can_ask(port) -> bool:
    """Whether ask_microscope() may be used on `port` (a ports.Port)."""
    return port.anonymous and port.name != SHUTTER_PORT


def ask_microscope(port: str) -> bool:
    """Whether a Nikon controller answers on the COM port `port`. Changes nothing
    on it. Raises if the port can't be opened, e.g. as another program uses it."""
    core = serial_core(port, "9600", VERSION_TIMEOUT_MS)
    try:
        core.setSerialPortCommand(port, VERSION_QUESTION, "\r")
        answer = core.getSerialPortAnswer(port, "\r")
    except RuntimeError:  # nothing within the timeout
        return False
    finally:
        unload_all(core)
    return VERSION_ANSWER.match(answer.strip()) is not None


def find_microscope() -> str:
    """The COM port on which the microscope answers, "" if there is none."""
    for port in list_ports():
        if can_ask(port):
            try:
                if ask_microscope(port.name):
                    return port.name
            except Exception:  # in use, or not working: not this one
                continue
    return ""


def _check_config(config: str) -> str:
    if not os.path.isfile(config):
        raise FileNotFoundError(f"Micro-Manager config not found: {config}")
    return os.path.abspath(config)


def start_mm(config: str, mm_path: str) -> CMMCorePlus:
    """Start a headless core and load the config with Micro-Manager's own loader
    (all or nothing: any device failing fails the whole load)."""
    core = new_core(mm_path)
    with DRIVER_LOCK:
        core.loadSystemConfiguration(_check_config(config))
    return core


def load_config(core: CMMCorePlus, config: str,
                ports: dict[str, str] | None = None) -> dict[str, str]:
    """Load a Micro-Manager .cfg file device by device.

    A device that fails to load or initialize is unloaded, the lines that
    refer to it are skipped, and the rest carry on. Devices whose hub failed
    are not initialized at all. Returns {label: error} for the failed devices.
    Handles the commands Micro-Manager's Configurator writes for this kind of
    setup (Device, Property, Parent, Label, FocusDirection, Delay, ConfigGroup);
    other lines (pixel size, equipment, ...) are ignored.

    ports: {label: COM port} to use instead of the file's; "" = there is none.
    """
    failed: dict[str, str] = {}
    devices: list[str] = []      # in config order
    parents: dict[str, str] = {}
    initialized = False

    def fail(label, error):
        failed[label] = str(error).strip() or type(error).__name__
        if label in core.getLoadedDevices():
            try:
                with DRIVER_LOCK:
                    core.unloadDevice(label)
            except Exception:
                pass

    def attempt(label, action, *args):
        if label in failed:
            return
        try:
            action(*args)
        except Exception as err:
            fail(label, err)

    def load(*device):
        with DRIVER_LOCK:
            core.loadDevice(*device)

    def initialize_all():
        # Same order as Micro-Manager: serial ports, then hubs, then the rest
        def rank(label):
            kind = core.getDeviceType(label)
            return 0 if kind == DeviceType.Serial else 1 if kind == DeviceType.Hub else 2
        for label in sorted((d for d in devices if d not in failed), key=rank):
            parent = parents.get(label)
            if parent in failed:
                fail(label, f"its hub {parent} failed to load")
            else:
                attempt(label, core.initializeDevice, label)

    with open(_check_config(config), encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            cmd, *args = line.split(",")
            if cmd == "Device" and len(args) >= 3:
                label = args[0]
                devices.append(label)
                port = (ports or {}).get(label, args[2])
                if port:
                    attempt(label, load, label, args[1], port)
                else:
                    fail(label, NO_MICROSCOPE)
            elif cmd == "Property" and len(args) >= 2:
                label, prop, value = args[0], args[1], ",".join(args[2:])
                if label == "Core":
                    if prop == "Initialize":
                        if value == "1":
                            initialize_all()
                            initialized = True
                    else:  # e.g. Core,Shutter,<label>: may name a failed device
                        _try(core.setProperty, "Core", prop, value)
                elif prop == "Port" and value in failed:
                    fail(label, f"its port failed to load: {failed[value]}")
                else:
                    attempt(label, core.setProperty, label, prop, value)
            elif cmd == "Parent" and len(args) >= 2:
                parents[args[0]] = args[1]
                attempt(args[0], core.setParentLabel, args[0], args[1])
            elif cmd == "Label" and len(args) >= 3:
                attempt(args[0], core.defineStateLabel, args[0], int(args[1]), ",".join(args[2:]))
            elif cmd == "FocusDirection" and len(args) >= 2:
                attempt(args[0], core.setFocusDirection, args[0], int(args[1]))
            elif cmd == "Delay" and len(args) >= 2:
                attempt(args[0], core.setDeviceDelayMs, args[0], float(args[1]))
            elif cmd == "ConfigGroup" and len(args) >= 2:
                if args[1] == "Create":
                    _try(core.defineConfigGroup, args[0])
                elif len(args) >= 5 and args[2] not in failed:
                    _try(core.defineConfig, args[0], args[1], args[2], args[3], ",".join(args[4:]))

    if not initialized:
        initialize_all()
    return failed


def _try(action, *args):
    """For config lines that belong to no single device: skip them if they fail."""
    try:
        action(*args)
    except Exception:
        pass


# ---------------------------------------------------------------- instruments

class Instrument:
    """Base class: reading and input checks shared by all instruments."""

    label = ""

    def __init__(self, core):
        self.core = core

    def read(self) -> dict[str, str]:
        """Return every property of the instrument with its current value."""
        values = {}
        for prop in self.core.getDevicePropertyNames(self.label):
            try:
                values[prop] = self.core.getProperty(self.label, prop)
            except Exception as e:  # some properties fail to read on certain hardware
                values[prop] = f"<error: {e}>"
        return values

    def allowed(self, prop: str) -> list[str]:
        """The property's allowed values (empty when any value is accepted)."""
        return list(self.core.getAllowedPropertyValues(self.label, prop))

    def limits(self, prop: str, default=(None, None)) -> tuple:
        """The property's (lower, upper) limits as reported by the adapter, else default."""
        if self.core.hasPropertyLimits(self.label, prop):
            return (self.core.getPropertyLowerLimit(self.label, prop),
                    self.core.getPropertyUpperLimit(self.label, prop))
        return default

    # --- input checks: raise before anything is sent to the hardware ---

    def _check_choice(self, prop: str, value) -> str:
        """Value must be one of the property's allowed values."""
        text = str(value)
        allowed = self.allowed(prop)
        if text not in allowed:
            raise ValueError(f"{self.label}.{prop}: {value!r} is not one of {allowed}")
        return text

    def _check_number(self, name: str, value, lo: float | None = None, hi: float | None = None) -> float:
        """Value must be a finite int or float, within [lo, hi] when given."""
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{self.label}.{name}: expected a number, got {type(value).__name__}")
        if not math.isfinite(value):
            raise ValueError(f"{self.label}.{name}: {value} is not a finite number")
        if (lo is not None and value < lo) or (hi is not None and value > hi):
            raise ValueError(f"{self.label}.{name}: {value} is outside [{lo}, {hi}]")
        return float(value)

    def _check_bool(self, name: str, value) -> bool:
        if not isinstance(value, bool):
            raise TypeError(f"{self.label}.{name}: expected True or False, got {value!r}")
        return value

    def _apply(self, changes: dict) -> None:
        """Write already-checked property values, then wait for the device to finish."""
        for prop, value in changes.items():
            self.core.setProperty(self.label, prop, value)
        if changes:
            self.core.waitForDevice(self.label)


# --- read-only

class SerialPort(Instrument):
    """The microscope's COM port. Its settings can only be changed before the hub is initialized
    (in the .cfg file), so it is read-only here."""

    label = "MicroscopePort"


class TE2000Hub(Instrument):
    """The TE2000 controller. All properties are read-only once connected."""

    label = "TE2000"


# --- writable

class Lamp(Instrument):
    """Halogen lamp."""

    label = "Lamp"

    def write(self, on: bool | None = None, voltage: float | None = None,
              control: str | None = None) -> None:
        """on: True/False. voltage: volts, within the lamp's limits.
        control: 'Control Pad' or 'Microscope'."""
        changes = {}
        if control is not None:
            changes["Control"] = self._check_choice("Control", control)
        if voltage is not None:
            lo, hi = self.limits("Voltage", LAMP_VOLTAGE_RANGE)
            changes["Voltage"] = self._check_number("Voltage", voltage, lo, hi)
        if on is not None:
            changes["OnOff"] = "1" if self._check_bool("on", on) else "0"
        self._apply(changes)


class StateDevice(Instrument):
    """A turret or switch with numbered positions (state) that also have names (label)."""

    def read(self) -> dict[str, str]:
        values = super().read()
        values["AllLabels"] = list(self.core.getStateLabels(self.label))
        return values

    def write(self, state: int | None = None, label: str | None = None) -> None:
        """Move to a position, given either its number (state, from 0) or its name (label)."""
        if (state is None) == (label is None):
            raise ValueError(f"{self.label}: give exactly one of state or label")
        if state is not None:
            if isinstance(state, bool) or not isinstance(state, int):
                raise TypeError(f"{self.label}.state: expected an int, got {state!r}")
            n = self.core.getNumberOfStates(self.label)
            if not 0 <= state < n:
                raise ValueError(f"{self.label}.state: {state} is outside 0..{n - 1}")
            self.core.setState(self.label, state)
        else:
            labels = list(self.core.getStateLabels(self.label))
            if label not in labels:
                raise ValueError(f"{self.label}.label: {label!r} is not one of {labels}")
            self.core.setStateLabel(self.label, label)
        self.core.waitForDevice(self.label)


class Nosepiece(StateDevice):
    """Objective turret, positions 0-5 ('Position-1'..'Position-6')."""

    label = "Nosepiece"


class OpticalPath(StateDevice):
    """Light-path switch: eyepiece, camera ports, etc. Positions 0-4."""

    label = "OpticalPath"


class FilterBlock(StateDevice):
    """Filter cube turret, positions 0-5 ('Position-1'..'Position-6')."""

    label = "FilterBlock"


class UniblitzShutter(Instrument):
    """Uniblitz shutter on its own VCM-D1 driver, over RS-232 on
    SHUTTER_PORT, not through the TE2000.
    The driver's front switch must be on REMOTE.

    Protocol (VCM-D1 manual): 9600 8N1, one byte per command, no terminator:
    base + offset, with base 64 for the global address (every unit on the
    chain) or 128 + 16 * n for the unit whose rear octal switch is n.
    The VCM-D1 never answers (its Tx line is not wired), so read() reports the
    last command sent: "Unknown" until the first one.
    See tests/manual/Uniblitz-Shutter/vcm_d1_demo.py for every command."""

    label = "ShutterPort"
    OPEN, CLOSE = 0, 1

    def __init__(self, core, address: int | None = VCM_D1_ADDRESS):
        super().__init__(core)
        self.base = 64 if address is None else 128 + 16 * address
        self.is_open: bool | None = None

    def read(self) -> dict[str, str]:
        values = super().read()
        values["Shutter"] = {None: "Unknown", True: "Open", False: "Closed"}[self.is_open]
        return values

    def write(self, open: bool) -> None:
        """open: True to open the shutter, False to close it."""
        is_open = self._check_bool("open", open)
        byte = self.base + (self.OPEN if is_open else self.CLOSE)
        # pymmcore's stub says bytes, but its CharVector takes signed chars and
        # rejects bytes above 127 (every local address); a list of signed ints works.
        self.core.writeToSerialPort(self.label, [byte - 256 if byte > 127 else byte])
        self.is_open = is_open


class ZStage(Instrument):
    """A focus drive. z_range=(min, max) in µm adds a safety limit on moves;
    without it, only the adapter's own limits (if any) apply."""

    step_prop = ""

    def __init__(self, core, z_range: tuple[float, float] | None = None):
        super().__init__(core)
        self.z_range = z_range

    def read(self) -> dict[str, str]:
        values = super().read()
        values["Position_um"] = self.core.getPosition(self.label)
        return values

    def position_limits(self) -> tuple:
        """(lo, hi) a move must stay within; either may be None (no limit)."""
        return self.z_range or self.limits("Position")

    def _check_position(self, position: float) -> float:
        lo, hi = self.position_limits()
        return self._check_number("position", position, lo, hi)

    def _move(self, position: float) -> None:
        self.core.setPosition(self.label, position)
        self.core.waitForDevice(self.label)


class Focus(ZStage):
    """Main focus (Z) drive."""

    label = "Focus"
    step_prop = "FocusStepSize_(nm)"

    def write(self, position: float | None = None, step_size_nm: int | None = None,
              move_by: float | None = None) -> None:
        """position: µm. move_by: µm from where the focus is now (give one of the
        two). step_size_nm: 25, 50 or 100."""
        if position is not None and move_by is not None:
            raise ValueError(f"{self.label}: give only one of position or move_by")
        changes = {}
        if step_size_nm is not None:
            if isinstance(step_size_nm, bool) or not isinstance(step_size_nm, int):
                raise TypeError(f"{self.label}.step_size_nm: expected an int, got {step_size_nm!r}")
            changes[self.step_prop] = self._check_choice(self.step_prop, step_size_nm)
        if move_by is not None:
            # Ask the microscope: the knob or Perfect Focus may have moved it
            # since the last read()
            position = (self.core.getPosition(self.label)
                        + self._check_number("move_by", move_by))
        if position is not None:
            position = self._check_position(position)
        self._apply(changes)
        if position is not None:
            self._move(position)


class PFSOffset(ZStage):
    """Perfect Focus offset lens."""

    label = "PFS-Offset"

    def write(self, position: float | None = None) -> None:
        """position: offset-lens position."""
        if position is not None:
            self._move(self._check_position(position))


class PerfectFocus(Instrument):
    """Perfect Focus System (PFS) autofocus."""

    label = "PerfectFocus"

    def write(self, on: bool) -> None:
        """on: True to lock focus, False to release it."""
        self._apply({"State": "on" if self._check_bool("on", on) else "off"})


INSTRUMENTS = [SerialPort, TE2000Hub, Lamp, Nosepiece, OpticalPath, FilterBlock,
               UniblitzShutter, Focus, PerfectFocus, PFSOffset]


# ---------------------------------------------------------------- setup

class Microscope:
    """The loaded instruments, by label: scope["Lamp"].write(on=True).
    failed: {label: error} for every instrument that did not load.
    port: the microscope's COM port, "" if it was not found."""

    def __init__(self, core, failed=None, port=""):
        self.core = core
        self.port = port
        self.failed = dict(failed or {})
        loaded = set(core.getLoadedDevices())
        self.instruments = {}
        for cls in INSTRUMENTS:
            if cls.label in self.failed:
                continue
            if cls.label not in loaded:
                self.failed[cls.label] = "not in the config file"
            elif cls is Focus:
                self.instruments[cls.label] = cls(core, z_range=FOCUS_Z_RANGE)
            else:
                self.instruments[cls.label] = cls(core)

    def __getitem__(self, label) -> Instrument:
        return self.instruments[label]

    @property
    def labels(self):
        return list(self.instruments)

    def read_all(self) -> dict[str, dict]:
        """read() of every loaded instrument; one that fails gives {"Error": ...}."""
        values = {}
        for label, inst in self.instruments.items():
            try:
                values[label] = inst.read()
            except Exception as err:
                values[label] = {"Error": str(err)}
        return values

    def make_safe(self):
        """Close the shutter and turn the lamp off, if they loaded. A failure in one
        does not skip the other; raises RuntimeError with what failed."""
        problems = []
        for cls, change in ((UniblitzShutter, {"open": False}), (Lamp, {"on": False})):
            instrument = self.instruments.get(cls.label)
            if instrument is None:
                continue
            try:
                instrument.write(**change)
                if cls is UniblitzShutter:
                    time.sleep(SHUTTER_SEND_S)
            except Exception as err:
                problems.append(f"{cls.label}: {err}")
        if problems:
            raise RuntimeError("The microscope may not be safe, check the shutter and the "
                               "lamp. " + "; ".join(problems))

    def close(self):
        """Unload every device, which releases the COM port."""
        unload_all(self.core)


def open_microscope(config=MM_CONFIG, mm_path=MM_PATH,
                    core: CMMCorePlus | None = None, port: str | None = None) -> Microscope:
    """Load the config device by device. Raises only if Micro-Manager or the
    config file is missing; devices that fail are listed in .failed.

    core: load into this core (it should have no devices loaded) instead of a
    new one, e.g. the GUI's, which its widgets are already connected to.
    port: the microscope's COM port; None = look for it, "" = it was not found
    (then only the shutter is loaded)."""
    if port is None:
        port = find_microscope()
    if core is None:
        core = new_core(find_mm(mm_path))
    try:
        ports = {SerialPort.label: port, UniblitzShutter.label: SHUTTER_PORT}
        return Microscope(core, load_config(core, config, ports), port)
    except Exception:
        unload_all(core)
        raise


def connect(config: str = MM_CONFIG, mm_path: str | None = MM_PATH) -> dict[str, Instrument]:
    """Load the config and return the instruments that loaded, by label."""
    return open_microscope(config, mm_path).instruments
