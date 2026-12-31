"""
FlipperSession: all the flipper mirrors plugged in, shared by the panels of
their page.

Everything sent to the mirrors runs on a background Worker, one job at a time
in the order asked for, so a click is never lost. A move is only started by its
job; the mirrors are then read every MOVING_MS until it has arrived. Otherwise
they are read every POLL_MS, so one flipped with the button on its side shows up.
"""

from collections import deque

from PySide6.QtCore import QObject, QTimer, Signal

from app.gui.qtbase import Relay, Worker
from app.hardware.flipper import FlipperMirrors

POLL_MS = 1000
MOVING_MS = 100


class FlipperSession(QObject):
    changed = Signal()  # the mirrors, their state, or `scanning` changed

    def __init__(self, simulated=False, parent=None):
        """simulated: add simulated mirrors to the ones found (debug mode)."""
        super().__init__(parent)
        self.mirrors = []   # MirrorState of each, by serial number
        self.scanned = False  # a scan has ended
        self.error = ""     # why the last scan failed
        self._hardware = FlipperMirrors(simulated)  # used by the jobs only
        self._scan_ended = []  # callbacks of the scan that is running or waiting
        self._queue = deque()  # (job, on_done, on_error) waiting to run
        self._worker = None
        self._relay = Relay(self)
        self._poll = QTimer(self)
        self._poll.timeout.connect(self._read_if_idle)

    @property
    def scanning(self):
        return bool(self._scan_ended)

    def scan(self, on_done=lambda: None):
        """Find and connect every mirror; then on_done(), also if it failed.
        While a scan runs, a second request waits for the same one."""
        self._scan_ended.append(on_done)
        if len(self._scan_ended) == 1:
            self._run(self._hardware.scan, self._scan_done, self._scan_failed)
            self.changed.emit()

    def move(self, serial, position):
        self._run(lambda: self._hardware.move(serial, position), self._show)

    def shutdown(self):
        """Wait for a running job, then free the mirrors (they stay where they are)."""
        self._poll.stop()
        self._queue.clear()
        worker, self._worker = self._worker, None
        if worker is not None:
            worker.join()
        self._hardware.close()

    # --- results, on the GUI thread

    def _scan_done(self, mirrors):
        self.error = ""
        self._end_scan(mirrors)

    def _scan_failed(self, err):
        self.error = str(err) or type(err).__name__
        self._end_scan(self.mirrors)

    def _end_scan(self, mirrors):
        ended, self._scan_ended = self._scan_ended, []
        self.scanned = True
        self._show(mirrors)
        for callback in ended:
            callback()

    def _show(self, mirrors):
        self.mirrors = mirrors
        if any(mirror.connected for mirror in mirrors):
            self._poll.start(MOVING_MS if any(m.moving for m in mirrors) else POLL_MS)
        else:
            self._poll.stop()
        self.changed.emit()

    # --- background jobs

    def _run(self, job, on_done, on_error=None):
        self._queue.append((job, on_done, on_error))
        self._next()

    def _next(self):
        if self._worker is not None or not self._queue:
            return
        job, on_done, on_error = self._queue.popleft()
        worker = Worker(job,
                        on_done=lambda result: self._finish(worker, on_done, result),
                        on_error=lambda err: self._finish(worker, on_error, err),
                        relay=self._relay)
        self._worker = worker
        worker.start()

    def _finish(self, worker, callback, value):
        if worker is not self._worker:  # abandoned by shutdown()
            return
        self._worker = None
        if callback is not None:
            callback(value)
        self._next()

    def _read_if_idle(self):
        if self._worker is None and not self._queue:
            self._run(self._hardware.read, self._show)
