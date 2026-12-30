"""
ScopeSession: the one open microscope shared by the MicroScope panels.

Every call through the session runs on a background Worker, one at a time,
because each write blocks until the device has finished moving. While a call
runs the session is busy and the panels grey themselves out. The result
comes back on the GUI thread through the session's Relay.

The session owns one Micro-Manager core (`core`) for the app's lifetime,
created on the first connect; every connect loads the config into it and
every disconnect unloads it. The mm_widgets panels are built on that
core after a connect, and torn down on `closing`, before the devices go.
The core is created on the GUI thread after the QApplication, so
pymmcore-plus uses Qt signals: device events raised on the worker thread
reach the widgets on the GUI thread.

The session keeps the latest read() of every instrument in `values`, the
allowed values / limits of their properties in `info` (read once, on connect),
and the instruments that failed to load in `failed` ({label: error}).
Panels subscribe() and redraw from these after every change.
"""

import os

from PySide6.QtCore import QObject, Signal

from app.config import MM_PATH
from app.gui.qtbase import Relay, Worker
from app.gui.qtbase import show_error as _show_error
from app.hardware.microscope import ZStage, find_mm, new_core, open_microscope, unload_all


class ScopeSession(QObject):
    changed = Signal()  # connection, busy state or values changed
    closing = Signal()  # the devices are about to be unloaded

    def __init__(self, parent=None):
        super().__init__(parent)
        self.core = None     # CMMCorePlus, created on the first connect
        self.scope = None    # Microscope, or None
        self.busy = False    # True while a call runs on the worker thread
        self.values = {}     # label -> {property: value}, from the latest read()
        self.info = {}       # label -> {"allowed": {prop: [...]}, "limits": {...}}
        self.failed = {}     # label -> error, for instruments that did not load
        self._worker = None
        self._relay = Relay(self)  # brings worker results to the GUI thread

    # --- state ------------------------------------------------------------------
    @property
    def connected(self):
        return self.scope is not None

    @property
    def ready(self):
        """Connected and free for a new call."""
        return self.connected and not self.busy

    def subscribe(self, callback):
        """callback() is called after every change of connection, busy state or values."""
        self.changed.connect(callback)

    def notify(self):
        self.changed.emit()

    def value(self, label, prop, default=""):
        return self.values.get(label, {}).get(prop, default)

    def allowed(self, label, prop):
        return self.info.get(label, {}).get("allowed", {}).get(prop, [])

    def limits(self, label, prop):
        """(lo, hi) for the property; either may be None."""
        return self.info.get(label, {}).get("limits", {}).get(prop, (None, None))

    # --- background calls ---------------------------------------------------------
    def run(self, job, on_done=None, on_error=None):
        """Run job() on the worker thread; then on_done(result) or on_error(err)
        on the GUI thread. Returns False (and does nothing) while busy."""
        if self.busy:
            return False
        worker = Worker(job,
                        on_done=lambda result: self._finish(worker, on_done, result),
                        on_error=lambda err: self._finish(worker, on_error or show_error, err),
                        relay=self._relay)
        self._worker = worker
        self.busy = True
        worker.start()
        self.notify()
        return True

    def _finish(self, worker, callback, value):
        if worker is not self._worker:  # abandoned by wait()
            return
        self._worker = None
        self.busy = False
        if callback is not None:
            callback(value)
        self.notify()

    def wait(self):
        """Block until a running call has finished (used on shutdown); its
        callback is dropped. Returns its Worker, or None."""
        worker, self._worker = self._worker, None
        if worker is not None:
            worker.join()
            self.busy = False
        return worker

    # --- microscope calls -----------------------------------------------------------
    def open(self, on_done, on_error, port=None):
        """Connect (on the worker; loading the config takes a few seconds). port: the
        microscope's COM port, None = look for it, "" = it was not found."""
        self.close()
        try:
            core = self._get_core()
        except Exception as err:  # Micro-Manager not installed / not found
            on_error(err)
            return

        def job():
            scope = open_microscope(core=core, port=port)
            try:
                return scope, _describe(scope), scope.read_all()
            except Exception:
                scope.close()
                raise

        def done(result):
            self.scope, self.info, self.values = result
            self.failed = dict(self.scope.failed)
            on_done()

        self.run(job, done, on_error)

    def _get_core(self):
        if self.core is None:
            # Qt signals for the core's events (see the module docstring)
            os.environ.setdefault("PYMM_SIGNALS_BACKEND", "qt")
            self.core = new_core(find_mm(MM_PATH))
        return self.core

    def close(self):
        """Unload all devices (frees the COM ports)."""
        if self.scope is not None:
            self.closing.emit()  # widgets on the core let go first
        self.scope = None
        self.values, self.info, self.failed = {}, {}, {}
        try:
            # Also after a connect abandoned by wait(): its devices are loaded
            if self.core is not None and len(self.core.getLoadedDevices()) > 1:
                unload_all(self.core)
        finally:
            self.notify()

    def shutdown(self):
        """On closing the app: wait for a running call, then close the shutter, turn
        the lamp off and unload all devices (also if one of the two failed)."""
        worker, scope = self.wait(), self.scope
        if scope is None and worker is not None and worker.outcome[0] == "ok":
            scope = worker.outcome[1][0]  # open()'s: connected, but not delivered yet
        try:
            if scope is not None:
                scope.make_safe()
        finally:
            self.close()

    def write(self, label, /, **kwargs):
        """instrument.write(**kwargs), then read the instrument back.
        (label is positional-only: StateDevice.write itself takes label=...)"""
        if not self.ready:
            return
        if label in self.failed:
            show_error(RuntimeError(f"{label} did not load, so it cannot be used:\n"
                                    f"{self.failed[label]}"))
            return
        instrument = self.scope[label]

        def job():
            instrument.write(**kwargs)
            return instrument.read()

        def failed(err):
            show_error(err)
            self.read(label)  # show what the device really did

        self.run(job, lambda values: self.values.__setitem__(label, values), failed)

    def read(self, label=None, on_done=None):
        """Read one instrument, or all of them when label is None;
        then on_done() if given."""
        if not self.ready:
            return
        scope = self.scope

        def store(values):
            if label is None:
                self.values.update(values)
            else:
                self.values[label] = values
            if on_done is not None:
                on_done()

        if label is None:
            self.run(scope.read_all, store)
        elif label not in self.failed:
            self.run(scope[label].read, store)


def show_error(err):
    title = "Invalid input" if isinstance(err, (ValueError, TypeError)) else "Microscope error"
    _show_error(title, err)


def _describe(scope):
    """Allowed values and limits of every property, for building the controls."""
    info = {}
    for label, inst in scope.instruments.items():
        allowed, limits = {}, {}
        for prop in inst.core.getDevicePropertyNames(label):
            allowed[prop] = inst.allowed(prop)
            limits[prop] = inst.limits(prop)
        if isinstance(inst, ZStage):
            limits["Position_um"] = inst.position_limits()
        info[label] = {"allowed": allowed, "limits": limits}
    return info
