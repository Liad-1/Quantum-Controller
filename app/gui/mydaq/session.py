"""
DeviceSession: the one open myDAQ shared by the Imaging and myDAQ pages.

Panels connect to `changed` (or call subscribe()) to be told when the device
is opened/closed or becomes busy/idle, and grey themselves out accordingly.
"""

from PySide6.QtCore import QObject, Signal

from app.hardware.mydaq import open_device


class DeviceSession(QObject):
    changed = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.device = None  # MyDaq / SimulatedDaq, or None
        self.busy = False   # True while a long operation (e.g. loopback) runs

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

    def open(self, name):
        """Open `name`; raises on failure (the session stays disconnected)."""
        self.close()
        self.device = open_device(name)
        self.notify()

    def close(self):
        """Close the device; it leaves both outputs at 0 V."""
        device, self.device = self.device, None
        try:
            if device is not None:
                device.close()
        finally:
            self.notify()

    def set_busy(self, busy):
        self.busy = busy
        self.notify()
