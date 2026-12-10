"""Read/write wrappers for the instruments in LabMicroScope.cfg (Nikon TE2000 on COM4).

Every instrument has read(), which returns all its properties as a dict.
Writable instruments also have write(), which checks every argument first and
raises ValueError/TypeError without touching the hardware if any is invalid.

Usage:
    from instruments import connect
    scope = connect()
    scope["Nosepiece"].write(label="Position-2")
    print(scope["Focus"].read())
"""

import math

from pymmcore_plus import CMMCorePlus

from mm_list_props import DEFAULT_CONFIG, find_mm, start_mm

# The 100 W halogen lamp of the TE2000 runs at up to 12 V. Used only if the
# adapter does not report its own limits for the Voltage property.
LAMP_VOLTAGE_RANGE = (0.0, 12.0)


class Instrument:
    """Base class: reading and input checks shared by all instruments."""

    label = ""

    def __init__(self, core: CMMCorePlus):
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

    # --- input checks: raise before anything is sent to the hardware ---

    def _check_choice(self, prop: str, value) -> str:
        """Value must be one of the property's allowed values."""
        text = str(value)
        allowed = list(self.core.getAllowedPropertyValues(self.label, prop))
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

    def _limits(self, prop: str, default=(None, None)) -> tuple:
        """The property's (lower, upper) limits as reported by the adapter, else default."""
        if self.core.hasPropertyLimits(self.label, prop):
            return (self.core.getPropertyLowerLimit(self.label, prop),
                    self.core.getPropertyUpperLimit(self.label, prop))
        return default

    def _apply(self, changes: dict) -> None:
        """Write already-checked property values, then wait for the device to finish."""
        for prop, value in changes.items():
            self.core.setProperty(self.label, prop, value)
        if changes:
            self.core.waitForDevice(self.label)


# ---------------------------------------------------------------- read-only

class SerialPort(Instrument):
    """COM4. Its settings can only be changed before the hub is initialized
    (in the .cfg file), so it is read-only here."""

    label = "COM4"


class TE2000Hub(Instrument):
    """The TE2000 controller. All properties are read-only once connected."""

    label = "TE2000"


# ---------------------------------------------------------------- writable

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
            lo, hi = self._limits("Voltage", LAMP_VOLTAGE_RANGE)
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
    """Uniblitz shutter driven by the TE2000."""

    label = "Uniblitz-Shutter"

    def write(self, open: bool | None = None, shutter_number: int | None = None) -> None:
        """open: True/False. shutter_number: 1, 2, 3 or 7."""
        changes = {}
        if shutter_number is not None:
            if isinstance(shutter_number, bool) or not isinstance(shutter_number, int):
                raise TypeError(f"{self.label}.shutter_number: expected an int, got {shutter_number!r}")
            changes["Shutter Number"] = self._check_choice("Shutter Number", shutter_number)
        if open is not None:
            changes["State"] = "1" if self._check_bool("open", open) else "0"
        self._apply(changes)


class ZStage(Instrument):
    """A focus drive. z_range=(min, max) in µm adds a safety limit on moves;
    without it, only the adapter's own limits (if any) apply."""

    step_prop = ""

    def __init__(self, core: CMMCorePlus, z_range: tuple[float, float] | None = None):
        super().__init__(core)
        self.z_range = z_range

    def read(self) -> dict[str, str]:
        values = super().read()
        values["Position_um"] = self.core.getPosition(self.label)
        return values

    def _check_position(self, position: float) -> float:
        lo, hi = self.z_range or self._limits("Position")
        return self._check_number("position", position, lo, hi)

    def _move(self, position: float) -> None:
        self.core.setPosition(self.label, position)
        self.core.waitForDevice(self.label)


class Focus(ZStage):
    """Main focus (Z) drive."""

    label = "Focus"
    step_prop = "FocusStepSize_(nm)"

    def write(self, position: float | None = None, step_size_nm: int | None = None) -> None:
        """position: µm. step_size_nm: 25, 50 or 100."""
        changes = {}
        if step_size_nm is not None:
            if isinstance(step_size_nm, bool) or not isinstance(step_size_nm, int):
                raise TypeError(f"{self.label}.step_size_nm: expected an int, got {step_size_nm!r}")
            changes[self.step_prop] = self._check_choice(self.step_prop, step_size_nm)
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


# ---------------------------------------------------------------- setup

INSTRUMENTS = [SerialPort, TE2000Hub, Lamp, Nosepiece, OpticalPath, FilterBlock,
               UniblitzShutter, Focus, PerfectFocus, PFSOffset]


def connect(config: str = DEFAULT_CONFIG, mm_path: str | None = None) -> dict[str, Instrument]:
    """Start Micro-Manager headless, load the config, and return the instruments by label."""
    core = start_mm(config, find_mm(mm_path))
    return {cls.label: cls(core) for cls in INSTRUMENTS}


if __name__ == "__main__":
    scope = connect()
    scope["Focus"].write(position=3800)
