"""
CoolLED pE-4000 LED light source over its USB virtual serial port, through
Micro-Manager's SerialManager adapter (a plain pymmcore core of its own, not
the microscope's).

    unit = open_pe4000()                     # the first pE-4000 found (find_ports)
    unit.load(470)                           # put the 470 nm LED in channel B
    unit.set_channel("B", on=True, level=30) # B on at 30%
    unit.all_off()
    unit.close()

Channels A-D are the LEDs: each holds one of four wavelengths at a time
(WAVELENGTHS), and is selected or not, on or off, at an intensity of 0-100%.
"Selected" channels are the ones the all-on / all-off commands (and the
Control Pod's on/off button and the global TTL input) switch. Channels E-H
are the TTL and 0-10 V analogue outputs on the rear 25-way connector.

The unit cannot report which channels have their analogue input on, the
outputs E-H or whether the Control Pod is locked, so open_pe4000() puts them
in a known state (inputs off, outputs low, pod unlocked) and the PE4000 object
remembers what it last set.

Protocol (CoolLED Commands Manual DOC-038): 57600 baud, 8N1, ASCII commands
ending in CR, reply lines ending in CR LF. The unit carries out one command
at a time and answers once it has finished; LOAD answers only once the new
LED is in place, which took up to 2.2 s on the lab's unit.
Windows needs CoolLED's driver (CoolLED-pE.inf) to give it COM ports.
See tests/manual/CoolLed/pe4000_demo.py for every command.
"""

import os
import re
import sys
import time
from dataclasses import dataclass

from app.config import MM_PATH
from app.hardware.microscope import DRIVER_LOCK, find_mm, unload_all

LEDS = "ABCD"
OUTPUTS = "EFGH"
WAVELENGTHS = {"A": (365, 385, 405, 435), "B": (460, 470, 490, 500),
               "C": (525, 550, 580, 595), "D": (635, 660, 740, 770)}
SIMULATED = "Simulated pE-4000"
USB_VID_PID = ("0483", "A080")
# Its two serial ports are interfaces MI_00 (A), MI_02 (B)
USB_ID = r"USB\VID_{}&PID_{}".format(*USB_VID_PID)
BAUD = "57600"
ANSWER_TIMEOUT_MS = 200  # silence that ends a reply of unknown length (replies take ~60 ms)
REPLY_TIMEOUT_S = 5.0    # longest wait for an expected reply (LOAD: up to ~2.2 s)
_CHANNEL = re.compile(r"([A-H])([SX])([NF])(\d{1,3})")


@dataclass(frozen=True)
class Channel:
    selected: bool  # switched by all_on() / all_off()
    on: bool
    level: int      # intensity %, 0-100


def parse_css(line):
    """'CSSAXF050BSN020' -> {'A': Channel(False, False, 50), 'B': Channel(True, True, 20)}"""
    return {ch: Channel(sel == "S", on == "N", int(level))
            for ch, sel, on, level in _CHANNEL.findall(line.removeprefix("CSS"))}


def find_ports():
    """The COM ports Windows gave plugged-in pE-4000s (serial port A first), from
    the registry. [] when there is none, or when CoolLED's driver is missing."""
    if sys.platform != "win32":
        return []
    import winreg
    ports = []
    for interface in ("MI_00", "MI_02"):
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                                 rf"SYSTEM\CurrentControlSet\Enum\{USB_ID}&{interface}")
        except OSError:
            continue
        with key:
            for i in range(winreg.QueryInfoKey(key)[0]):
                try:
                    with winreg.OpenKey(key, rf"{winreg.EnumKey(key, i)}\Device Parameters") as p:
                        port = winreg.QueryValueEx(p, "PortName")[0]
                except OSError:
                    continue
                if port not in ports and _port_present(port):
                    ports.append(port)
    return ports


def _port_present(port):
    """The registry remembers unplugged devices too; SERIALCOMM lists only present ports."""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DEVICEMAP\SERIALCOMM") as key:
            return any(winreg.EnumValue(key, i)[1] == port
                       for i in range(winreg.QueryInfoKey(key)[1]))
    except OSError:
        return False


def _serial_core(port, mm_path=None):
    """A pymmcore core with only SerialManager's `port`, set up for the pE-4000."""
    import pymmcore
    path = find_mm(mm_path or MM_PATH)
    with DRIVER_LOCK:  # the microscope's core may be loading at the same time
        os.environ["PATH"] = path + os.pathsep + os.environ.get("PATH", "")
        core = pymmcore.CMMCore()
        core.setDeviceAdapterSearchPaths([path])
        core.loadDevice(port, "SerialManager", port)
    try:
        for prop, value in {"BaudRate": BAUD, "DataBits": "8", "Parity": "None",
                            "StopBits": "1", "Handshaking": "Off",
                            "AnswerTimeout": str(ANSWER_TIMEOUT_MS)}.items():
            core.setProperty(port, prop, value)
        core.initializeDevice(port)
    except Exception:
        unload_all(core)
        raise
    return core


def open_pe4000(port=None, mm_path=None):
    """Connect to the pE-4000 on `port` (default: the first one find_ports()
    finds; SIMULATED for one with no hardware), check it is one, and put the
    state it cannot report in a known one."""
    if port == SIMULATED:
        core, port = SimulatedSerial(), SIMULATED
    else:
        if port is None:
            ports = find_ports()
            if not ports:
                raise RuntimeError("No pE-4000 found. Check that it is on and plugged in, "
                                   "and that CoolLED's USB driver is installed.")
            port = ports[0]
        core = _serial_core(port, mm_path)
    unit = PE4000(core, port)
    try:
        unit.start()
    except Exception:
        unit.close()
        raise
    return unit


class PE4000:
    """A connected pE-4000. Every method blocks until the unit has answered;
    call them from one thread at a time."""

    def __init__(self, core, port):
        self.core = core
        self.port = port
        self.model = ""
        self.versions = {}    # XVER: {"XFW_VER": "2.0.13", ...}
        self.channels = {}    # {"A": Channel, ...}, from the last reply that listed them
        self.loaded = {}      # {"A": 365, ...}: the wavelength in use in each channel
        # Not reported by the unit: what this object last set
        self.analogue = dict.fromkeys(LEDS, False)
        self.outputs = {ch: Channel(True, False, 0) for ch in OUTPUTS}
        self.pod_locked = False

    # --- serial I/O

    def _readline(self):
        try:
            return self.core.getSerialPortAnswer(self.port, "\n").strip()
        except RuntimeError:  # nothing within AnswerTimeout
            return None

    def send(self, command, until=None):
        """Send `command`; return its reply lines: up to the first one starting
        with `until` (a str) or `until` lines (an int), waiting up to
        REPLY_TIMEOUT_S; with None, until the unit falls silent."""
        self.core.setSerialPortCommand(self.port, command, "\r")
        lines = []
        deadline = time.monotonic() + REPLY_TIMEOUT_S
        while True:
            line = self._readline()
            if line is None:
                if until is None:
                    return lines
                if time.monotonic() >= deadline:
                    raise TimeoutError(f"pE-4000 did not answer {command} in time "
                                       f"(got {lines or 'nothing'})")
                continue
            if line:
                lines.append(line)
                self._track(line)
            if (isinstance(until, str) and line.startswith(until)) or \
                    (isinstance(until, int) and len(lines) >= until):
                return lines

    def _track(self, line):
        """Keep channels / loaded up to date from any reply that reports them."""
        if line.startswith("CSS"):
            self.channels.update({ch: c for ch, c in parse_css(line).items() if ch in LEDS})
        elif m := re.fullmatch(r"C([A-D])(\d{3})([NF])", line):  # e.g. CB050F
            old = self.channels.get(m[1], Channel(True, False, 0))
            self.channels[m[1]] = Channel(old.selected, m[3] == "N", int(m[2]))
        elif m := re.fullmatch(r"LAM:([A-D]):(\d+)", line):
            self.loaded[m[1]] = int(m[2])

    # --- connection

    def start(self):
        """Check the model, read everything it reports, and set what it doesn't."""
        for _ in range(3):  # it greets with two lines on connect
            if self._readline() is None:
                break
        reply = self.send("XMODEL", until="XMODEL")
        self.model = reply[-1].partition("=")[2]
        if "pE-4000" not in self.model:
            raise RuntimeError(f"{self.port} is not a pE-4000: it answered {reply}")
        self.versions = dict(line.split("=", 1) for line in self.send("XVER") if "=" in line)
        self.send("XLIVE=NO", until="XLIVE")
        self.lock_pod(False)
        for ch in LEDS:
            self.set_analogue(ch, False)
        self.set_outputs({ch: (False, 0) for ch in OUTPUTS})
        self.read()

    def close(self):
        unload_all(self.core)

    def shut_down(self):
        """Leave every LED and output off and the pod unlocked, then close."""
        try:
            self.all_off()
            self.set_outputs({ch: (False, 0) for ch in OUTPUTS})
            self.lock_pod(False)
        finally:
            self.close()

    # --- reading

    def read(self):
        """Ask for every channel's state and the loaded wavelengths."""
        self.send("CSS?", until="CSS")
        self.send("LAMS", until=4)

    # --- LEDs A-D

    def set_channel(self, ch, selected=None, on=None, level=None):
        """Change any of a channel's settings, keeping the others. Turning a
        channel on also selects it (the unit refuses on and deselected)."""
        _check(ch, LEDS)
        old = self.channels.get(ch, Channel(True, False, 0))
        level = old.level if level is None else _level(level)
        on = old.on if on is None else bool(on)
        selected = (old.selected if selected is None else bool(selected)) or on
        self.send(f"CSS{ch}{'S' if selected else 'X'}{'N' if on else 'F'}{level:03d}",
                  until="CSS")

    def all_on(self):
        """Turn on every selected channel (like the pod's on/off button)."""
        self.send("CSN", until="CSS")

    def all_off(self):
        """Turn off every selected channel."""
        self.send("CSF", until="CSS")

    def brighter(self):
        """Brightest channel +1%, the others in proportion."""
        self.send("CS+", until=4)

    def dimmer(self):
        self.send("CS-", until=4)

    def load(self, wavelength):
        """Put the LED of `wavelength` (nm) into use in its channel."""
        wavelength = int(wavelength)
        if not any(wavelength in waves for waves in WAVELENGTHS.values()):
            raise ValueError(f"The pE-4000 has no {wavelength} nm LED")
        self.send(f"LOAD:{wavelength}", until="LAM:")

    def set_analogue(self, ch, on):
        """on: the channel's intensity follows its 0-10 V analogue input."""
        _check(ch, LEDS)
        self.send(f"AN{ch}{'N' if on else 'F'}", until="AN")
        self.analogue[ch] = bool(on)

    # --- outputs E-H, the pod

    def set_outputs(self, outputs):
        """outputs: {"E": (ttl_high, level %), ...}; analogue out = level / 10 V."""
        for ch in outputs:
            _check(ch, OUTPUTS)
        values = {ch: Channel(True, bool(high), _level(level))
                  for ch, (high, level) in outputs.items()}
        self.send("CSS" + "".join(f"{ch}S{'N' if c.on else 'F'}{c.level:03d}"
                                  for ch, c in values.items()), until="CSS")
        self.outputs.update(values)

    def lock_pod(self, locked):
        """locked: the Control Pod's buttons do nothing."""
        self.send(f"PORT:P={'OFF' if locked else 'ON'}", until="PORT")
        self.pod_locked = bool(locked)


def _check(ch, allowed):
    if ch not in allowed or len(ch) != 1:
        raise ValueError(f"Channel must be one of {', '.join(allowed)}, got {ch!r}")


def _level(level):
    if isinstance(level, bool) or not isinstance(level, int):
        raise TypeError(f"Intensity must be a whole number of %, got {level!r}")
    if not 0 <= level <= 100:
        raise ValueError(f"Intensity must be 0-100%, got {level}")
    return level


class SimulatedSerial:
    """Stands in for the core and the unit: answers the commands PE4000 sends
    as the lab's pE-4000 does (used with --debug and by the tests)."""

    def __init__(self):
        self.sent = []
        self.channels = {ch: Channel(True, False, 50) for ch in LEDS + OUTPUTS}
        self.loaded = {ch: waves[0] for ch, waves in WAVELENGTHS.items()}
        self._replies = ["CoolLED precisExcite", "Hello, pleased to meet you."]

    def setSerialPortCommand(self, port, command, term):
        self.sent.append(command)
        self._replies += self._answer(command.upper())

    def getSerialPortAnswer(self, port, term):
        if not self._replies:
            raise RuntimeError("Serial answer timed out")
        return self._replies.pop(0) + "\r"

    def unloadAllDevices(self):
        pass

    def _css(self):
        return "CSS" + "".join(f"{ch}{'S' if c.selected else 'X'}{'N' if c.on else 'F'}"
                               f"{c.level:03d}" for ch, c in self.channels.items() if ch in LEDS)

    def _short(self, ch):
        c = self.channels[ch]
        return f"C{ch}{c.level:03d}{'N' if c.on else 'F'}"

    def _answer(self, command):
        if command == "XMODEL":
            return ["XMODEL=pE-4000"]
        if command == "XVER":
            return ["XFW_VER=2.0.13", "XHW_VER=1", "XDATA_VER=1.0", "XPOD_FW=0.0.0"]
        if command == "CSS?":
            return [self._css()]
        if command == "LAMS":
            return [f"LAM:{ch}:{nm}" for ch, nm in self.loaded.items()]
        if command in ("CSN", "CSF"):
            on = command == "CSN"
            picked = [ch for ch in LEDS if self.channels[ch].selected]
            for ch in picked:
                c = self.channels[ch]
                self.channels[ch] = Channel(c.selected, on, c.level)
            return [self._short(ch) for ch in picked] + [self._css()]
        if command in ("CS+", "CS-"):
            step = 1 if command == "CS+" else -1
            top = max(self.channels[ch].level for ch in LEDS) or 1
            new_top = min(100, max(0, top + step))
            for ch in LEDS:
                c = self.channels[ch]
                self.channels[ch] = Channel(c.selected, c.on, round(c.level * new_top / top))
            return [self._short(ch) for ch in LEDS]
        if command.startswith("CSS"):
            for ch, sel, on, level in _CHANNEL.findall(command[3:]):
                selected = sel == "S"
                self.channels[ch] = Channel(selected, on == "N" and selected, int(level))
            return [self._css()]
        if m := re.fullmatch(r"LOAD:(\d+)", command):
            ch = next((ch for ch, waves in WAVELENGTHS.items() if int(m[1]) in waves), None)
            if ch is None:
                return []
            self.loaded[ch] = int(m[1])
            return [self._short(ch), f"LAM:{ch}:{m[1]}"]
        if re.fullmatch(r"AN[A-D][NF]", command) or command.startswith(("PORT:P=", "XLIVE=")):
            return [command]
        return []
