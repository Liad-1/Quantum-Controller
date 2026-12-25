"""
DeviceSession: the one open waveform generator (myDAQ or mioDAQ) shared by
the Imaging and Waveform Generator pages.

Panels connect to `changed` (or call subscribe()) to be told when the device
is opened/closed or becomes busy/idle, and grey themselves out accordingly.

After an error from the device they call check(), which disconnects it if it
has stopped working (e.g. unplugged), so it can be connected again.

It also checks once, when created, whether real devices can be used on this PC
(driver_problem): the pages show why not.
"""

import contextlib

from PySide6.QtCore import QObject, Signal

from app.hardware import mydaq
from app.hardware.mydaq import MYDAQ, open_device


class DeviceSession(QObject):
    changed = Signal()
    lost = Signal(str)  # the device stopped working and was disconnected: why

    def __init__(self, parent=None):
        super().__init__(parent)
        self.device = None  # MyDaq / SimulatedDaq, or None
        self.busy = False   # True while a long operation (e.g. loopback) runs
        self.problem = ""   # why the last device was lost, until the next open/close
        # Why real myDAQs / mioDAQs can't be used on this PC, or None if they can
        self.driver_problem = mydaq.driver_problem()

    @property
    def connected(self):
        return self.device is not None

    @property
    def ready(self):
        """Connected and free for a new operation."""
        return self.connected and not self.busy

    def subscribe(self, callback):
        """callback() is called after every change of device or busy state."""
        self.changed.connect(callback)

    def notify(self):
        self.changed.emit()

    def open(self, name, kind=MYDAQ):
        """Open `name` (SIMULATED opens a simulated `kind` device); raises on
        failure (the session stays disconnected)."""
        self.close()
        self.device = open_device(name, kind)
        self.notify()

    def close(self):
        """Close the device; it leaves both outputs at 0 V."""
        device, self.device = self.device, None
        self.problem = ""
        try:
            if device is not None:
                device.close()
        finally:
            self.notify()

    def check(self, error):
        """After `error` from the device (and with no operation running on it):
        disconnect it if it no longer works. Returns True if it was lost."""
        device = self.device
        if device is None or device.responds():
            return False
        self.device, self.problem = None, str(error)
        with contextlib.suppress(Exception):
            device.close()  # frees what it can, for the next connection
        self.notify()
        self.lost.emit(self.problem)
        return True

    def set_busy(self, busy):
        self.busy = busy
        self.notify()
