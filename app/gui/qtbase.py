"""
Shared Qt helpers for the GUI.

  * Worker       - runs a job on a background thread; its result comes back
                   on the GUI thread through a Relay (or is polled).
  * Relay        - runs calls from background threads on the GUI thread.
  * PlotWidget   - a matplotlib Figure with its canvas and zoom/pan toolbar.
  * show_error   - a modal error message.
  * set_status   - a grey (normal), red (warning) or green (ok) status label.
  * STYLESHEET   - the app-wide style behind set_status.
"""

import threading

import matplotlib
from PySide6.QtCore import QObject, QRunnable, QThreadPool, Signal
from PySide6.QtWidgets import QApplication, QMessageBox, QVBoxLayout, QWidget

matplotlib.use("QtAgg")
from matplotlib.backends.backend_qtagg import (  # noqa: E402
    FigureCanvasQTAgg, NavigationToolbar2QT)
from matplotlib.figure import Figure  # noqa: E402

MUTED = "#444"
WARN = "#c0392b"
OK = "#1e8449"

# Labels with the dynamic property "status" ("muted" / "warn" / "ok"), see set_status
STYLESHEET = f"""
QLabel[status="muted"] {{ color: {MUTED}; }}
QLabel[status="warn"]  {{ color: {WARN}; }}
QLabel[status="ok"]    {{ color: {OK}; }}
"""


class Relay(QObject):
    """
    Carries calls from background threads to the GUI thread: deliver(fn)
    from any thread runs fn() on the GUI thread (a queued signal). Make one
    per owner (a session) and keep it as long as the owner; never one per
    call, because deleting a QObject while a pool thread may still hold a
    reference to it aborts the app.
    """

    _delivered = Signal(object)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._delivered.connect(self._run)

    def deliver(self, fn):
        self._delivered.emit(fn)

    def _run(self, fn):
        fn()


class Worker:
    """
    job() on a thread from Qt's thread pool (a plain object, not a QObject).

    With a relay, on_done(result) or on_error(exception) runs on the GUI
    thread when the job ends. Without one, poll is_alive() and read
    `outcome`: ("ok", result) or ("error", exception) once the job has ended.

    The callbacks are dropped on the GUI thread once called, so a pool
    thread never holds the last reference to a Qt object.
    """

    def __init__(self, job, on_done=None, on_error=None, relay=None):
        self._job = job
        self._callbacks = (on_done, on_error)
        self._relay = relay
        self._started = False
        self._done = threading.Event()  # set once the job (and its delivery) is done
        self.outcome = None

    def start(self):
        self._started = True
        QThreadPool.globalInstance().start(QRunnable.create(self._run))

    def _run(self):
        try:
            try:
                self.outcome = ("ok", self._job())
            except Exception as err:
                self.outcome = ("error", err)
            if self._relay is not None:
                self._relay.deliver(self._deliver)
        finally:
            self._done.set()

    def _deliver(self):
        """On the GUI thread: the callback for the outcome."""
        (on_done, on_error), self._callbacks = self._callbacks, (None, None)
        self._job = self._relay = None
        kind, value = self.outcome
        callback = on_done if kind == "ok" else on_error
        if callback is not None:
            callback(value)

    def is_alive(self):
        return self._started and not self._done.is_set()

    def join(self):
        if self._started:
            self._done.wait()


class PlotWidget(QWidget):
    """A matplotlib figure with the zoom/pan toolbar above it.
    `figure` and `canvas` are what app.plotting draws on."""

    def __init__(self, parent=None, figsize=(9, 6)):
        super().__init__(parent)
        self.figure = Figure(figsize=figsize, dpi=100)
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.toolbar = NavigationToolbar2QT(self.canvas, self)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.toolbar)
        layout.addWidget(self.canvas, 1)


def show_error(title, text, parent=None):
    QMessageBox.critical(parent or QApplication.activeWindow(), title, str(text))


def set_status(label, text, warn=False, ok=False):
    """Show `text` on a status label, red if `warn`, green if `ok`."""
    label.setText(text)
    label.setProperty("status", "warn" if warn else "ok" if ok else "muted")
    label.style().unpolish(label)  # re-apply the stylesheet for the new property
    label.style().polish(label)
