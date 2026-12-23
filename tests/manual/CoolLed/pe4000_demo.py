"""Run every USB command of the CoolLED pE-4000 light source, one demo at a time.

    python tests/manual/CoolLed/pe4000_demo.py
    python tests/manual/CoolLed/pe4000_demo.py --step              (Enter between demos)
    python tests/manual/CoolLed/pe4000_demo.py --only info load    (run some demos only)
    python tests/manual/CoolLed/pe4000_demo.py --port COM12 --level 10

Before running: the pE-4000 needs CoolLED's driver (CoolLED-pE.inf, from
coolled.com), or Windows lists its two "USB Virtual Serial Port"s with an error and
gives them no COM port. Either of its two COM ports accepts commands; by default the
script finds port A from the unit's USB ID (VID 0483, PID A080).

SAFETY: channel A includes 365 and 385 nm UV LEDs, and 740/770 nm on channel D are
near-infrared and invisible. Don't look into the light guide or the objective.

Protocol (CoolLED Commands Manual DOC-038): 57600 baud, 8N1, ASCII commands ending in
CR, every reply line ending in CR LF. The unit carries out one command at a time and
answers only after it has finished. Channels A-D are the LEDs; E-H are the TTL and
0-10 V analogue outputs on the rear 25-way D connector.

    CSS?                      status of every channel, e.g. CSSAXF050BSN020CSF050DSF050
    CSS<x><S|X><N|F><nnn>...  per channel: Selected/deselected (X), oN/oFF, intensity %
    CSN / CSF                 all selected channels on / off (like the pod's on/off)
    CS+ / CS-                 brightest channel up / down 1%, the others in proportion
    LAMBDAS / LAMS            all 16 wavelengths / the 4 loaded ones
    LOAD:<nnn>                load a wavelength into its channel
    AN<x>N / AN<x>F           channel x's 0-10 V analogue input on / off
    PORT:P=OFF / =ON          lock / unlock the Control Pod
    XLIVE=YES / =NO           report channel states every 10 s / only on change
    XVER                      firmware and hardware versions

The serial port is opened through Micro-Manager's SerialManager adapter in
drivers/micromanager, the same way the app opens the TE2000's COM4.
"""

import argparse
import os
import re
import sys
import time
import winreg

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))

from app.config import MM_PATH  # noqa: E402
from app.hardware.microscope import find_mm, new_core  # noqa: E402

LEDS = "ABCD"
OUTPUTS = "EFGH"
WAVELENGTHS = {"A": (365, 385, 405, 435), "B": (460, 470, 490, 500),
               "C": (525, 550, 580, 595), "D": (635, 660, 740, 770)}
INVISIBLE = {740, 770}
USB_ID = r"USB\VID_0483&PID_A080"
CHANNEL = re.compile(r"([A-H])([SX])([NF])(\d{1,3})")
# Most commands answer in ~60 ms, but LOAD answers only once the new LED is in
# place: 0.06-2.2 s measured on this unit. Waiting for a reply gives up after this.
REPLY_TIMEOUT_S = 5.0


def find_port() -> str:
    """The COM port Windows gave the pE-4000's serial port A (or B), from the registry."""
    for interface in ("MI_00", "MI_02"):
        key_path = rf"SYSTEM\CurrentControlSet\Enum\{USB_ID}&{interface}"
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                for i in range(winreg.QueryInfoKey(key)[0]):
                    instance = winreg.EnumKey(key, i)
                    try:
                        with winreg.OpenKey(key, rf"{instance}\Device Parameters") as params:
                            return winreg.QueryValueEx(params, "PortName")[0]
                    except OSError:
                        continue
        except OSError:
            continue
    raise SystemExit("No COM port for the pE-4000. Plug it in, install CoolLED's driver "
                     "(Device Manager shows its serial ports with an error without it), "
                     "or pass --port.")


def parse_css(line: str) -> dict[str, tuple[bool, bool, int]]:
    """'CSSAXF050BSN020' -> {'A': (selected=False, on=False, 50), 'B': (True, True, 20)}."""
    return {ch: (sel == "S", on == "N", int(level))
            for ch, sel, on, level in CHANNEL.findall(line.removeprefix("CSS"))}


class PE4000:
    """A pE-4000 on a serial port."""

    def __init__(self, port: str, mm_path: str | None = None):
        self.port = port
        self.core = new_core(find_mm(mm_path or MM_PATH))
        self.core.loadDevice(port, "SerialManager", port)
        for prop, value in {"BaudRate": "57600", "DataBits": "8", "Parity": "None",
                            "StopBits": "1", "Handshaking": "Off",
                            "AnswerTimeout": "500"}.items():
            self.core.setProperty(port, prop, value)
        self.core.initializeDevice(port)
        greeting = self.read_lines()  # some firmware greets with a line or two on connect
        for line in greeting:
            print(f"    <- {line}  (greeting)")

    def readline(self) -> str | None:
        """One reply line without its CR LF, or None after AnswerTimeout with nothing."""
        try:
            return self.core.getSerialPortAnswer(self.port, "\n").strip()
        except RuntimeError:
            return None

    def read_lines(self, until: str | int | None = None, command: str = "",
                   timeout: float = REPLY_TIMEOUT_S) -> list[str]:
        """Reply lines: up to the first starting with `until` (a str), or `until` lines
        (an int), giving up after `timeout` s; or, with None, until the unit is silent
        for one AnswerTimeout."""
        lines: list[str] = []
        deadline = time.monotonic() + timeout
        while True:
            line = self.readline()
            if line is None and until is not None and time.monotonic() < deadline:
                continue  # still busy: LOAD takes up to ~2 s before it answers
            if line is None:
                if until is not None:
                    wanted = f"a line starting {until!r}" if isinstance(until, str) else f"{until} lines"
                    print(f"    !! {command or 'read'}: timed out waiting for {wanted}; "
                          f"got {lines or 'nothing'}")
                return lines
            if line:
                lines.append(line)
            if isinstance(until, str) and line.startswith(until):
                return lines
            if isinstance(until, int) and len(lines) >= until:
                return lines

    def send(self, command: str, until: str | int | None = None, quiet: bool = False) -> list[str]:
        if not quiet:
            print(f"    -> {command}")
        self.core.setSerialPortCommand(self.port, command, "\r")
        lines = self.read_lines(until, command)
        if not quiet:
            for line in lines:
                print(f"    <- {line}")
        return lines

    # --- commands

    def status(self, quiet: bool = False) -> dict[str, tuple[bool, bool, int]]:
        lines = self.send("CSS?", until="CSS", quiet=quiet)
        return parse_css(lines[-1]) if lines else {}

    def set(self, **channels: tuple[bool, bool, int]) -> None:
        """set(A=(selected, on, level), ...): one long CSS command for any channels A-H."""
        parts = "".join(f"{ch}{'S' if sel else 'X'}{'N' if on else 'F'}{level:03d}"
                        for ch, (sel, on, level) in channels.items())
        self.send("CSS" + parts, until="CSS")

    def on(self, channel: str, level: int) -> None:
        self.set(**{channel: (True, True, level)})

    def off(self, channel: str, level: int) -> None:
        self.set(**{channel: (True, False, level)})

    def global_on(self, on: bool) -> None:
        self.send("CSN" if on else "CSF", until="CSS")

    def loaded(self, quiet: bool = False) -> dict[str, str]:
        """{'A': '365', ...}: the wavelength in each channel's ready-for-use position."""
        lines = self.send("LAMS", until=4, quiet=quiet)
        return dict(line.split(":")[1:3] for line in lines if line.startswith("LAM:"))

    def load(self, wavelength: int | str) -> None:
        self.send(f"LOAD:{wavelength}", until="LAM:")

    def analogue(self, channel: str, on: bool) -> None:
        self.send(f"AN{channel}{'N' if on else 'F'}", until="AN")

    def lock_pod(self, locked: bool) -> None:
        self.send(f"PORT:P={'OFF' if locked else 'ON'}", until="PORT")

    def live(self, on: bool) -> None:
        self.send(f"XLIVE={'YES' if on else 'NO'}", until="XLIVE")


# ---------------------------------------------------------------- demos

def demo_info(pe: PE4000, level: int):
    print("Versions, all 16 wavelengths, the 4 loaded ones, and every channel's state.")
    pe.send("XVER")
    pe.send("LAMBDAS", until=16)
    pe.loaded()
    pe.status()


def demo_pod_lock(pe: PE4000, level: int):
    print("Control Pod locked for 5 s: press its buttons, nothing should happen.")
    pe.lock_pod(True)
    time.sleep(5.0)
    pe.lock_pod(False)
    print("  Pod unlocked again.")


def demo_channels(pe: PE4000, level: int):
    print(f"Each channel A-D on for 1 s at {level}%, one after another.")
    for ch in LEDS:
        print(f"  channel {ch}")
        pe.on(ch, level); time.sleep(1.0); pe.off(ch, level)


def demo_intensity(pe: PE4000, level: int):
    print("Channel B steps through 0, 10, 25, 50 and 100%, 1 s each.")
    for pct in (0, 10, 25, 50, 100):
        pe.on("B", pct); time.sleep(1.0)
    pe.off("B", level)


def demo_long_css(pe: PE4000, level: int):
    print("One command sets all four channels: A 10%, B 30%, C 50%, D 70%, all on for 2 s.")
    pe.set(A=(True, True, 10), B=(True, True, 30), C=(True, True, 50), D=(True, True, 70))
    time.sleep(2.0)
    pe.set(**{ch: (True, False, level) for ch in LEDS})


def demo_global(pe: PE4000, level: int):
    print("A and C selected, B and D deselected: global on lights only A and C.")
    pe.set(A=(True, False, level), B=(False, False, level),
           C=(True, False, level), D=(False, False, level))
    pe.global_on(True); time.sleep(1.5); pe.global_on(False)
    print("  The same again with every channel selected.")
    pe.set(**{ch: (True, False, level) for ch in LEDS})
    pe.global_on(True); time.sleep(1.5); pe.global_on(False)


def demo_global_intensity(pe: PE4000, level: int):
    print("All channels on (A 10%, B 20%, C and D 40%): CS+ 10 times, then CS- 10 times.")
    print("Each step moves the brightest channel by 1% and the others in proportion.")
    pe.set(A=(True, True, 10), B=(True, True, 20), C=(True, True, 40), D=(True, True, 40))
    for command in ("CS+", "CS-"):
        for _ in range(10):
            pe.send(command, until=4, quiet=True)  # one line per channel, e.g. CA011N
            time.sleep(0.1)
        print(f"  after 10 x {command}:")
        pe.status()
    pe.global_on(False)
    pe.set(**{ch: (True, False, level) for ch in LEDS})


def demo_load(pe: PE4000, level: int):
    print(f"Every wavelength loaded in turn and lit for 0.7 s at {level}%.")
    for ch, waves in WAVELENGTHS.items():
        for nm in waves:
            note = "  (near-IR, invisible)" if nm in INVISIBLE else ""
            print(f"  {nm} nm on channel {ch}{note}")
            pe.load(nm)
            pe.on(ch, level); time.sleep(0.7); pe.off(ch, level)


def demo_analogue(pe: PE4000, level: int):
    print("Channel B's 0-10 V analogue input on for 5 s, then off.")
    print("While it's on, the voltage on that input sets B's intensity (0 V = 0%),")
    print("and the pod shows a curve instead of an intensity bar.")
    pe.analogue("B", True)
    pe.on("B", level)
    time.sleep(5.0)
    pe.off("B", level)
    pe.analogue("B", False)


def demo_outputs(pe: PE4000, level: int):
    print("Outputs E-H on the rear 25-way connector: TTL high, analogue at 25/50/75/100%")
    print("(2.5/5/7.5/10 V) for 5 s, then TTL low and 0 V. Use a meter or a scope.")
    pe.set(E=(True, True, 25), F=(True, True, 50), G=(True, True, 75), H=(True, True, 100))
    time.sleep(5.0)
    pe.set(**{ch: (True, False, 0) for ch in OUTPUTS})


def demo_live(pe: PE4000, level: int):
    print("Live reporting: the unit sends every channel's state every 10 s. Listening 12 s.")
    pe.live(True)
    end = time.monotonic() + 12.0
    while time.monotonic() < end:
        line = pe.readline()
        if line:
            print(f"    <- {line}")
    pe.live(False)


DEMOS = [demo_info, demo_pod_lock, demo_channels, demo_intensity, demo_long_css,
         demo_global, demo_global_intensity, demo_load, demo_analogue, demo_outputs,
         demo_live]
NAMES = {d.__name__.removeprefix("demo_"): d for d in DEMOS}


def restore(pe: PE4000, wavelengths: dict[str, str], state: dict[str, tuple[bool, bool, int]]):
    """Leave every LED off, with its starting wavelength, selection and intensity;
    outputs E-H low; analogue inputs, live reporting off; pod unlocked."""
    steps = [lambda: pe.global_on(False)]
    steps += [lambda ch=ch: pe.analogue(ch, False) for ch in LEDS]
    steps += [lambda nm=nm: pe.load(nm) for nm in wavelengths.values() if nm.isdigit()]
    steps += [lambda: pe.set(**{ch: (sel, False, lvl) for ch, (sel, _, lvl) in state.items()
                                if ch in LEDS}),
              lambda: pe.set(**{ch: (True, False, 0) for ch in OUTPUTS}),
              lambda: pe.live(False),
              lambda: pe.lock_pod(False)]
    for step in steps:
        try:
            step()
        except Exception as err:
            print(f"    (failed: {err})")
    pe.core.unloadAllDevices()


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n", 1)[0])
    parser.add_argument("--port", help="COM port (default: found from the unit's USB ID)")
    parser.add_argument("--level", type=int, default=20, choices=range(101), metavar="0-100",
                        help="intensity %% for the on/off demos (default: 20)")
    parser.add_argument("--only", nargs="+", choices=NAMES, metavar="DEMO",
                        help=f"run only these demos: {', '.join(NAMES)}")
    parser.add_argument("--step", action="store_true", help="wait for Enter before each demo")
    parser.add_argument("--mm-path", help="Micro-Manager folder (default: drivers/micromanager)")
    args = parser.parse_args()

    port = args.port or find_port()
    print(f"pE-4000 on {port}. Don't look into the light guide: channel A is UV.\n")
    pe = PE4000(port, args.mm_path)
    wavelengths = pe.loaded()
    state = pe.status()
    if not state:
        pe.core.unloadAllDevices()
        raise SystemExit(f"No answer to CSS? on {port}: is it the pE-4000, and is it on?")
    demos = [NAMES[n] for n in args.only] if args.only else DEMOS
    try:
        pe.global_on(False)
        for i, demo in enumerate(demos, 1):
            print(f"\n[{i}/{len(demos)}] {demo.__name__.removeprefix('demo_').replace('_', ' ')}")
            if args.step:
                input("  Enter to run... ")
            demo(pe, args.level)
            time.sleep(1.0)
        print("\nDone.")
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        print("Turning everything off and restoring the starting wavelengths:")
        restore(pe, wavelengths, state)


if __name__ == "__main__":
    main()
