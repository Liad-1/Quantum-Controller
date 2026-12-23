"""Run every RS-232 command of the Uniblitz VCM-D1 shutter driver on COM5, one at a time.

    python tests/manual/Uniblitz-Shutter/vcm_d1_demo.py
    python tests/manual/Uniblitz-Shutter/vcm_d1_demo.py --step          (Enter between demos)
    python tests/manual/Uniblitz-Shutter/vcm_d1_demo.py --address 3     (rear octal switch = 3)
    python tests/manual/Uniblitz-Shutter/vcm_d1_demo.py --port COM6

Before running: set the front LOCAL/REMOTE switch to REMOTE (LOCAL ignores RS-232),
key switch to STD, N.O./N.C. switch to N.C.

The VCM-D1 only receives (its Tx line is not wired), so it never answers and
this script cannot read the shutter's state. Watch or listen to the shutter,
and put a meter on CONTROL pin 6 for the AUX demo.

Protocol (VCM-D1 manual, Specifications): 9600 baud, 8N1, no flow control,
one byte per command, no terminator. byte = base + offset, where
base = 64 for the global address (every unit on the chain, whatever its octal
switch says) or 128 + 16 * n for the unit whose switch is set to n (0-7):

    +0 open   +1 close   +2 trigger (toggle)   +3 reset
    +4 AUX enable (pin 6 low)   +5 AUX disable (pin 6 high)
    +6 gate on   +7 gate off

The serial port is opened through Micro-Manager's SerialManager adapter in
drivers/micromanager, the same way the app opens the TE2000's COM4.
"""

import argparse
import os
import sys
import time
from typing import cast

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")))

from app.config import MM_PATH  # noqa: E402
from app.hardware.microscope import find_mm, new_core  # noqa: E402

OPEN, CLOSE, TRIGGER, RESET, AUX_ON, AUX_OFF, GATE_ON, GATE_OFF = range(8)
NAMES = ["open", "close", "trigger", "reset", "AUX enable", "AUX disable", "gate on", "gate off"]

# The manual specifies a repeat exposure of 35 ms and a 6 ms minimum exposure
# (VS25 shutter); shorter than that and the shutter may not open fully.
MIN_EXPOSURE_S = 0.006
MIN_PERIOD_S = 0.035


class VCMD1:
    """One VCM-D1 (or all of them on the chain, with address=None) on a serial port."""

    def __init__(self, port: str, address: int | None = None, mm_path: str | None = None):
        if address is not None and not 0 <= address <= 7:
            raise ValueError(f"address must be 0-7 or None (global), got {address}")
        self.port = port
        self.base = 64 if address is None else 128 + 16 * address
        self.core = new_core(find_mm(mm_path or MM_PATH))
        self.core.loadDevice(port, "SerialManager", port)
        for prop, value in {"BaudRate": "9600", "DataBits": "8", "Parity": "None",
                            "StopBits": "1", "Handshaking": "Off"}.items():
            self.core.setProperty(port, prop, value)
        self.core.initializeDevice(port)

    def send(self, offset: int) -> None:
        byte = self.base + offset
        # pymmcore's stub says bytes, but its CharVector takes signed chars and
        # rejects bytes above 127 (every local address); a list of signed ints works.
        data = cast(bytes, [byte - 256 if byte > 127 else byte])
        self.core.writeToSerialPort(self.port, data)
        print(f"    -> {NAMES[offset]:<11} (byte {byte}, 0x{byte:02X})")

    def open(self):        self.send(OPEN)
    def close(self):       self.send(CLOSE)
    def trigger(self):     self.send(TRIGGER)
    def reset(self):       self.send(RESET)
    def aux(self, on: bool):  self.send(AUX_ON if on else AUX_OFF)
    def gate(self, on: bool): self.send(GATE_ON if on else GATE_OFF)

    def expose(self, seconds: float) -> None:
        """Open for `seconds`, then close (timed by this PC, so a few ms of jitter)."""
        self.open()
        time.sleep(max(seconds, MIN_EXPOSURE_S))
        self.close()

    def shutdown(self) -> None:
        """Leave the unit closed, AUX high and the gate on, then free the port."""
        for offset in (CLOSE, AUX_OFF, GATE_ON):
            try:
                self.send(offset)
            except Exception as err:
                print(f"    ({NAMES[offset]} failed: {err})")
        self.core.unloadAllDevices()


# ---------------------------------------------------------------- demos

def demo_open_close(s: VCMD1):
    print("Shutter opens, stays open 1 s, closes.")
    s.open(); time.sleep(1.0); s.close()


def demo_exposures(s: VCMD1):
    print("Timed exposures of 500, 100 and 20 ms, 0.5 s apart.")
    for ms in (500, 100, 20):
        print(f"  {ms} ms")
        s.expose(ms / 1000)
        time.sleep(0.5)


def demo_pulse_train(s: VCMD1, hz: float = 5.0, count: int = 10):
    period = max(1 / hz, MIN_PERIOD_S)
    print(f"{count} exposures of 20 ms at {1 / period:.1f} Hz.")
    for _ in range(count):
        t0 = time.perf_counter()
        s.expose(0.020)
        time.sleep(max(0.0, period - (time.perf_counter() - t0)))


def demo_trigger(s: VCMD1):
    print("Trigger toggles the shutter: the first one opens it, the second closes it.")
    s.trigger(); time.sleep(1.0); s.trigger()


def demo_trigger_reset(s: VCMD1):
    print("A shutter opened by trigger is closed by reset.")
    s.trigger(); time.sleep(1.0); s.reset()


def demo_open_reset(s: VCMD1):
    print("A shutter opened by open is NOT closed by reset: it stays open until close.")
    s.open(); time.sleep(1.0)
    s.reset()
    print("  (still open?)"); time.sleep(1.5)
    s.close()


def demo_aux(s: VCMD1):
    print("AUX output (front CONTROL pin 6): low for 2 s, then back high. Use a meter.")
    s.aux(True); time.sleep(2.0); s.aux(False)


def demo_gate(s: VCMD1):
    print("Gate off disables the TRIGGER input; gate on enables it again.")
    print("Pulses on the rear TRIGGER BNC are ignored while the gate is off.")
    print("This also sends RS-232 triggers with the gate off: watch whether they act.")
    s.gate(False); time.sleep(0.5)
    s.trigger(); time.sleep(1.0); s.trigger()
    time.sleep(0.5)
    s.gate(True); time.sleep(0.5)
    print("  gate on again: trigger should toggle the shutter.")
    s.trigger(); time.sleep(1.0); s.trigger()


DEMOS = [demo_open_close, demo_exposures, demo_pulse_train, demo_trigger,
         demo_trigger_reset, demo_open_reset, demo_aux, demo_gate]


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n", 1)[0])
    parser.add_argument("--port", default="COM5", help="serial port (default: COM5)")
    parser.add_argument("--address", type=int, choices=range(8), metavar="0-7",
                        help="the unit's rear octal switch; omit to send global commands")
    parser.add_argument("--step", action="store_true", help="wait for Enter before each demo")
    parser.add_argument("--mm-path", help="Micro-Manager folder (default: drivers/micromanager)")
    args = parser.parse_args()

    where = "global address" if args.address is None else f"address {args.address}"
    print(f"VCM-D1 on {args.port}, {where}. Switch must be on REMOTE.\n")
    shutter = VCMD1(args.port, args.address, args.mm_path)
    try:
        shutter.close()
        shutter.gate(True)
        shutter.aux(False)
        for i, demo in enumerate(DEMOS, 1):
            print(f"\n[{i}/{len(DEMOS)}] {demo.__name__.removeprefix('demo_').replace('_', ' ')}")
            if args.step:
                input("  Enter to run... ")
            demo(shutter)
            time.sleep(1.0)
        print("\nDone.")
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        print("Leaving the shutter closed:")
        shutter.shutdown()


if __name__ == "__main__":
    main()
