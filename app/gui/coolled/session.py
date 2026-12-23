"""
LightSession: the one open pE-4000 shared by the panels of its page.

Every command blocks until the unit answers (LOAD takes up to ~2 s), so each
runs on a background Worker. Commands queue up and run one at a time, in the
order they were asked for, so a click is never lost while another command
runs. While connected, the session also reads the unit every POLL_MS, so a
change made on the Control Pod shows up; a poll is skipped while commands
are waiting.

Panels subscribe() and redraw from the unit's state (session.unit.channels,
.loaded, .analogue, .outputs, .pod_locked) after every change.
"""

from collections import deque

from PySide6.QtCore import QObject, QTimer, Signal

from app.gui.qtbase import Relay, Worker
from app.gui.qtbase import show_error as _show_error
from app.hardware.coolled import find_ports, open_pe4000

POLL_MS = 2000


class LightSession(QObject):
    changed = Signal()  # connection, busy state or the unit's state changed

    def __init__(self, parent=None):
        super().__init__(parent)
        self.unit = None      # PE4000, or None
        self.connecting = False
        self._queue = deque()  # (job, on_done, on_error) waiting to run
        self._worker = None
        self._relay = Relay(self)
        self._poll = QTimer(self)
        self._poll.setInterval(POLL_MS)
        self._poll.timeout.connect(self._read_if_idle)

    @property
    def connected(self):
        return self.unit is not None

    @property
    def busy(self):
        return self._worker is not None

    @property
    def idle(self):
        """Nothing running or waiting: the unit's state includes every command asked for."""
        return self._worker is None and not self._queue

    def subscribe(self, callback):
        self.changed.connect(callback)

    # --- background calls

    def run(self, job, on_done=None, on_error=None):
        """Queue job(); it runs on the worker after the ones before it. Then
        on_done(result) or on_error(err) on the GUI thread (default: show it)."""
        self._queue.append((job, on_done, on_error))
        self._next()

    def _next(self):
        if self._worker is not None or not self._queue:
            return
        job, on_done, on_error = self._queue.popleft()
        worker = Worker(job,
                        on_done=lambda result: self._finish(worker, on_done, result),
                        on_error=lambda err: self._finish(worker, on_error or show_error, err),
                        relay=self._relay)
        self._worker = worker
        worker.start()
        self.changed.emit()

    def _finish(self, worker, callback, value):
        if worker is not self._worker:  # abandoned by shutdown()
            return
        self._worker = None
        if callback is not None:
            callback(value)
        self.changed.emit()
        self._next()

    # --- connection

    def ports(self):
        return find_ports()

    def open(self, port, on_done, on_error):
        """Connect to the pE-4000 on `port` (SIMULATED for one with no hardware)."""
        if self.connecting:
            return
        self.close()
        self.connecting = True

        def done(unit):
            self.connecting = False
            self.unit = unit
            self._poll.start()
            on_done()

        def failed(err):
            self.connecting = False
            on_error(err)

        self.run(lambda: open_pe4000(port), done, failed)

    def close(self):
        """Free the port (the LEDs stay as they are)."""
        self._poll.stop()
        self._queue.clear()
        unit, self.unit = self.unit, None
        if unit is None:
            return
        self._wait()
        try:
            unit.close()
        finally:
            self.changed.emit()

    def shutdown(self):
        """On closing the app: wait for a running command, then turn every LED
        and output off, unlock the pod and free the port."""
        self._poll.stop()
        self._queue.clear()
        worker = self._wait()
        unit, self.unit = self.unit, None
        if unit is None and self.connecting and worker is not None and worker.outcome[0] == "ok":
            unit = worker.outcome[1]  # opened, but not delivered yet
        self.connecting = False
        if unit is not None:
            unit.shut_down()

    def _wait(self):
        """Block until a running command has ended; its callback is dropped.
        Returns its Worker, or None."""
        worker, self._worker = self._worker, None
        if worker is not None:
            worker.join()
        return worker

    # --- commands

    def do(self, method, *args, **kwargs):
        """unit.<method>(*args, **kwargs) on the worker. If it fails, the
        error is shown and the unit read again, to show what it really did."""
        if self.unit is None:
            return
        unit = self.unit

        def failed(err):
            show_error(err)
            self.read()

        self.run(lambda: getattr(unit, method)(*args, **kwargs), None, failed)

    def read(self):
        if self.unit is not None:
            self.run(self.unit.read, None, lambda err: None)  # a failed poll stays quiet

    def _read_if_idle(self):
        if self.idle:
            self.read()


def show_error(err):
    title = "Invalid input" if isinstance(err, (ValueError, TypeError)) else "Light source error"
    _show_error(title, err)
