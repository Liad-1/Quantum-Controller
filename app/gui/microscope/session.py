"""
ScopeSession: the one open microscope shared by the MicroScope panels.

Every call to the microscope runs on a background thread, one at a time,
because each write blocks until the device has finished moving. While a call
runs the session is busy and the panels grey themselves out. The result is
handed back to the Tk thread by polling with after().

The session keeps the latest read() of every instrument in `values`, the
allowed values / limits of their properties in `info` (read once, on connect),
and the instruments that failed to load in `failed` ({label: error}).
Panels subscribe() and redraw from these after every change.
"""

import threading
from tkinter import messagebox

from app.hardware.microscope import ZStage, open_microscope

POLL_MS = 30


class ScopeSession:
    def __init__(self, widget):
        """widget: any Tk widget, used for after() polling."""
        self._widget = widget
        self.scope = None    # Microscope, or None
        self.busy = False    # True while a call runs on the worker thread
        self.values = {}     # label -> {property: value}, from the latest read()
        self.info = {}       # label -> {"allowed": {prop: [...]}, "limits": {...}}
        self.failed = {}     # label -> error, for instruments that did not load
        self._listeners = []
        self._worker = None
        self._outcome = None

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
        self._listeners.append(callback)

    def notify(self):
        for callback in self._listeners:
            callback()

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
        on the Tk thread. Returns False (and does nothing) while busy."""
        if self.busy:
            return False

        def work():
            try:
                self._outcome = ("ok", job())
            except Exception as err:
                self._outcome = ("error", err)

        self._outcome = None
        self._worker = threading.Thread(target=work, daemon=True)
        self._worker.start()
        self.busy = True
        self.notify()
        self._widget.after(POLL_MS, self._poll, on_done, on_error)
        return True

    def _poll(self, on_done, on_error):
        if self._worker is None:  # finished via wait()
            return
        if self._worker.is_alive():
            self._widget.after(POLL_MS, self._poll, on_done, on_error)
            return
        self._worker = None
        self.busy = False
        kind, value = self._outcome
        if kind == "ok":
            if on_done is not None:
                on_done(value)
        elif on_error is not None:
            on_error(value)
        else:
            show_error(value)
        self.notify()

    def wait(self):
        """Block until a running call has finished (used on shutdown)."""
        if self._worker is not None:
            self._worker.join()
            self._worker = None
            self.busy = False

    # --- microscope calls -----------------------------------------------------------
    def open(self, on_done, on_error):
        """Connect (on the worker; loading the config takes a few seconds)."""
        self.close()

        def job():
            scope = open_microscope()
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

    def close(self):
        """Unload all devices (frees COM4)."""
        scope, self.scope = self.scope, None
        self.values, self.info, self.failed = {}, {}, {}
        try:
            if scope is not None:
                scope.close()
        finally:
            self.notify()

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

    def read(self, label=None):
        """Read one instrument, or all of them when label is None."""
        if not self.ready:
            return
        scope = self.scope
        if label is None:
            self.run(scope.read_all, self.values.update)
        elif label in self.failed:
            return
        else:
            self.run(scope[label].read, lambda values: self.values.__setitem__(label, values))


def show_error(err):
    title = "Invalid input" if isinstance(err, (ValueError, TypeError)) else "Microscope error"
    messagebox.showerror(title, str(err))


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
