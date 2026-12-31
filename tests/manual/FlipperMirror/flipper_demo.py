"""A small Qt window that controls the Thorlabs MFF flipper mirror over USB.

    python tests/manual/FlipperMirror/flipper_demo.py
    python tests/manual/FlipperMirror/flipper_demo.py --serial 37012174
    python tests/manual/FlipperMirror/flipper_demo.py --simulate     (no hardware)

Opening the window only reads the flipper; the mirror moves when a button is
clicked. Check that the beam path is safe first.

Needs pylablib and the Thorlabs USB driver (installed with Kinesis). Close the
Kinesis program first: only one program can use the flipper at a time.

Positions are 0 and 1, as in pylablib (Kinesis calls them 1 and 2).
"""

import argparse
import sys
import time
from pathlib import Path

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QGridLayout, QLabel, QPushButton, QVBoxLayout, QWidget

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from app.gui.qtbase import Relay, Worker, set_status  # noqa: E402
from app.gui.startup import make_application  # noqa: E402

SERIAL = "37012174"
POLL_MS = 500         # how often the position is read (the flipper has a button too)
MOVE_TIMEOUT_S = 5.0  # the slowest transit time is 2.8 s


class SimulatedMFF:
    """Stands in for pylablib's MFF: takes 0.5 s to flip."""

    def __init__(self):
        self._state, self._arrives = 0, 0.0

    def get_state(self):
        return None if time.monotonic() < self._arrives else self._state

    def move_to_state(self, state):
        if state != self._state:
            self._state, self._arrives = state, time.monotonic() + 0.5

    def close(self):
        pass


def open_mff(serial):
    # pylablib imports PyQt5 if it can, even for its device drivers. Two Qt
    # versions don't belong in one program, so make that import fail.
    sys.modules.setdefault("PyQt5", None)  # type: ignore[arg-type]
    from pylablib.devices import Thorlabs

    found = [number for number, _ in Thorlabs.list_kinesis_devices()]
    if serial not in found:
        raise RuntimeError(f"Flipper {serial} not found (found: {', '.join(found) or 'none'}). "
                           "Is it plugged in, and is Kinesis closed?")
    return Thorlabs.MFF(serial)


class FlipperWindow(QWidget):
    """Talks to the flipper on a background thread, one job at a time."""

    def __init__(self, open_device, name):
        super().__init__()
        self._open_device = open_device
        self._device = None
        self._worker = None
        self._state = None
        self._moving = False
        self._relay = Relay(self)

        self.setWindowTitle(f"Flipper mirror - {name}")
        self.position = QLabel("-")
        self.position.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.position.setStyleSheet("font-size: 28px; font-weight: bold; padding: 16px;")
        self.buttons = [QPushButton(f"Position {state}") for state in (0, 1)]
        self.flip = QPushButton("Flip")
        self.status = QLabel()
        self.status.setWordWrap(True)

        grid = QGridLayout()
        for state, button in enumerate(self.buttons):
            button.setCheckable(True)
            button.clicked.connect(lambda _=False, state=state: self.move_to(state))
            grid.addWidget(button, 0, state)
        self.flip.clicked.connect(lambda: self.move_to(1 - self._state))
        grid.addWidget(self.flip, 1, 0, 1, 2)
        layout = QVBoxLayout(self)
        layout.addWidget(self.position)
        layout.addLayout(grid)
        layout.addWidget(self.status)
        self.setMinimumWidth(320)

        self.timer = QTimer(self, interval=POLL_MS)
        self.timer.timeout.connect(self.poll)
        self.show_state(None)
        set_status(self.status, "Connecting...")
        self._run(self._connect, self._connected)

    # ---- on the background thread

    def _connect(self):
        self._device = self._open_device()
        return self._device.get_state()

    def _move(self, state):
        """Flip, and return the seconds until the flipper reports it has arrived."""
        start = time.perf_counter()
        self._device.move_to_state(state)
        while self._device.get_state() != state:
            if time.perf_counter() - start > MOVE_TIMEOUT_S:
                raise TimeoutError(f"The mirror did not reach position {state} "
                                   f"in {MOVE_TIMEOUT_S:g} s")
            time.sleep(0.02)
        return time.perf_counter() - start

    # ---- on the GUI thread

    def _run(self, job, on_done):
        self._worker = Worker(job, on_done, self._failed, self._relay)
        self._worker.start()

    def _busy(self):
        return self._worker is not None and self._worker.is_alive()

    def _connected(self, state):
        set_status(self.status, "Connected", ok=True)
        self.show_state(state)
        self.timer.start()

    def _failed(self, err):
        self.timer.stop()  # reopen the window to try again
        self.show_state(None)
        self.position.setText("Error")
        set_status(self.status, f"{err or type(err).__name__}", warn=True)

    def poll(self):
        if not self._busy():
            self._run(self._device.get_state, self._polled)

    def _polled(self, state):
        if not self._moving:  # else it was read before the click
            self.show_state(state)

    def move_to(self, state):
        if self._busy():  # a position read is running: it takes a few ms
            self._worker.join()
        self.timer.stop()  # started again by moved()
        self._moving = True
        self.show_state(None)

        def moved(seconds):
            self._moving = False
            self.show_state(state)
            set_status(self.status, f"Reached position {state} in {seconds:.2f} s", ok=True)
            self.timer.start()

        self._run(lambda: self._move(state), moved)
        set_status(self.status, f"Moving to position {state}...")

    def show_state(self, state):
        """state: 0, 1 or None (moving or unknown, so nothing can be clicked)"""
        self._state = state
        self.position.setText("..." if state is None else f"Position {state}")
        for i, button in enumerate(self.buttons):
            button.setChecked(i == state)
            button.setEnabled(state is not None)
        self.flip.setEnabled(state is not None)

    def closeEvent(self, event):
        self.timer.stop()
        if self._worker is not None:
            self._worker.join()  # let a flip end before the USB port is freed
        if self._device is not None:
            self._device.close()
            self._device = None
        super().closeEvent(event)


def main():
    parser = argparse.ArgumentParser(description=(__doc__ or "").partition("\n")[0])
    parser.add_argument("--serial", default=SERIAL, help=f"serial number (default: {SERIAL})")
    parser.add_argument("--simulate", action="store_true", help="use a simulated flipper")
    args = parser.parse_args()

    app = make_application(sys.argv[:1])
    if args.simulate:
        window = FlipperWindow(SimulatedMFF, "simulated")
    else:
        window = FlipperWindow(lambda: open_mff(args.serial), args.serial)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
