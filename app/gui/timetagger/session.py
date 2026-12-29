"""
TaggerSession: the one open Time Tagger shared by the panels of its page and the
Imaging page.

Scanning and connecting take seconds, so they run on a background Worker, one
at a time; meanwhile the session is busy and the panels grey themselves out.
They do so too while counting, except for the Stop button. While an Imaging run
counts its pixels (imaging) the tagger's settings and connection are locked; the
live count still works.

A tagger starts with its own trigger levels. The input of the scan's pulses
(PULSE_CHANNEL) gets PULSE_TRIGGER_V instead, on connecting or when it is chosen.
"""

from PySide6.QtCore import QObject, Signal

from app import config
from app.gui.qtbase import Relay, Worker
from app.hardware.timetagger import list_taggers, open_tagger


def set_pulse_trigger(device):
    """Set the trigger level of the input that gets the scan's pulses."""
    if config.PULSE_CHANNEL in device.channels:
        device.set_trigger_level(config.PULSE_CHANNEL, config.PULSE_TRIGGER_V)


def _open(serial):
    device = open_tagger(serial)
    try:
        set_pulse_trigger(device)
    except Exception:
        device.close()
        raise
    return device


class TaggerSession(QObject):
    changed = Signal()  # connection, busy, counting or imaging state changed
    closing = Signal()  # the tagger is about to be freed

    def __init__(self, parent=None):
        super().__init__(parent)
        self.device = None  # TimeTaggerDevice / SimulatedTagger, or None
        self.busy = False
        self.counting = False  # a live count is running
        self.imaging = False   # an Imaging run counts its pixels
        self._worker = None
        self._opening = False  # the worker is opening a tagger (not scanning)
        self._relay = Relay(self)

    @property
    def connected(self):
        return self.device is not None

    def subscribe(self, callback):
        """callback() is called after every change of connection, busy or counting state."""
        self.changed.connect(callback)

    def set_counting(self, on):
        self.counting = on
        self.changed.emit()

    def set_imaging(self, on):
        self.imaging = on
        self.changed.emit()

    def scan(self, on_done, on_error):
        """on_done(serials of the connected taggers)"""
        self._run(list_taggers, on_done, on_error)

    def open(self, serial, on_done, on_error):
        def done(device):
            self.device = device
            on_done()

        if not self.busy:
            self.close()
            self._run(lambda: _open(serial), done, on_error, opening=True)

    def _run(self, job, on_done, on_error, opening=False):
        if self.busy:
            return
        worker = Worker(job,
                        on_done=lambda result: self._finish(worker, on_done, result),
                        on_error=lambda err: self._finish(worker, on_error, err),
                        relay=self._relay)
        self._worker, self._opening, self.busy = worker, opening, True
        worker.start()
        self.changed.emit()

    def _finish(self, worker, callback, value):
        if worker is not self._worker:  # abandoned by shutdown()
            return
        self._worker, self.busy = None, False
        callback(value)
        self.changed.emit()

    def close(self):
        """Free the tagger."""
        if self.device is None:
            return
        self.closing.emit()
        device, self.device = self.device, None
        try:
            device.close()
        finally:
            self.changed.emit()

    def shutdown(self):
        """Wait for a running scan or connect, then free the tagger."""
        worker, self._worker = self._worker, None
        if worker is not None:
            worker.join()
            self.busy = False
            kind, value = worker.outcome
            if self._opening and kind == "ok":
                self.device = value  # opened, but not delivered yet
        self.close()
