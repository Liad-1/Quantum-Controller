"""
LoopbackPanel: send the configured signal, record it back, show the result.

The test itself is app.hardware.loopback.run_loopback; this panel runs it in
a Worker thread, draws the recording live (LiveComparison), and then shows
the final LoopbackResult (table + plot).

The live view plays the recording back rather than drawing whatever has
arrived: the real myDAQ delivers data in bursts (the first ~0.8 s is held
back to line up the recording), which would jump over whole scan lines.
Playback starts once PREBUFFER_S has arrived and then either
* shows one output sample every LIVE_POINT_MS (config.py, slow motion, so
  every point is seen; the Run button skips to the end once recording is
  done), or
* with LIVE_POINT_MS = 0, runs at the recording's own speed (the Grid view
  every GRID_LIVE_MS, the other views every POLL_MS).
Layout: app/gui/ui/loopback_panel.ui.
"""

import queue
import time

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QButtonGroup, QGroupBox, QRadioButton

from app.config import LIVE_POINT_MS
from app.gui.qtbase import Worker, show_error
from app.gui.ui.ui_loopback_panel import Ui_LoopbackPanel
from app.hardware.loopback import format_table, run_loopback
from app.plotting.compare import (GRID, VIEWS, GridPosition, LiveComparison,
                                  plot_comparison)
from app.waveforms.raster import get_scan

OVERSAMPLE = 10  # AI samples recorded per AO sample
POLL_MS = 100    # how often the GUI draws new data / checks for the end
GRID_LIVE_MS = 16   # real-time Grid playback: one frame per 60 Hz screen refresh
                    # (it only blits the point, ~4 ms; other views redraw fully)
PREBUFFER_S = 0.3   # recording to have in hand before live playback starts
GRID_POLL_MS = 200  # how often the idle Grid view measures ai0 / ai1


def _timer(parent, slot):
    """A precise single-shot timer; start(ms) (re)arms it, stop() cancels it."""
    timer = QTimer(parent)
    timer.setSingleShot(True)
    timer.setTimerType(Qt.TimerType.PreciseTimer)
    timer.timeout.connect(slot)
    return timer


class LoopbackPanel(QGroupBox):
    def __init__(self, session, get_signal, clock_rate, figure, canvas, parent=None):
        """
        get_signal : callable -> (waveform (N, 2), ao0_name, ao1_name)
        figure, canvas : where the result is plotted
        """
        super().__init__(parent)
        self.ui = ui = Ui_LoopbackPanel()
        ui.setupUi(self)
        self.session = session
        self.get_signal = get_signal
        self.clock_rate = clock_rate
        self.figure, self.canvas = figure, canvas
        self._worker = None   # Worker while a test runs
        self._last = None     # (result, ao0_name, ao1_name) of the last run
        self._chunks = queue.Queue()  # recording pieces from the worker thread
        self._live = None             # LiveComparison while running
        self._grid = None             # GridPosition while the idle grid is shown
        self._poll_timer = _timer(self, self._poll)
        self._grid_timer = _timer(self, self._poll_grid)
        _, x_um, y_um, _, _ = get_scan()
        self._grid_um = (x_um, y_um)  # scan grid pixel positions (µm)

        ui.runButton.clicked.connect(self.start)
        self.view_group = QButtonGroup(self)
        for name in VIEWS:
            button = QRadioButton(name)
            button.setChecked(name == GRID)
            ui.viewChoicesLayout.addWidget(button)
            self.view_group.addButton(button)
        self.view_group.buttonClicked.connect(lambda _button: self._show_view())

        session.subscribe(self._update)
        self._show_view()
        self._update()

    def view(self):
        return self.view_group.checkedButton().text()

    # --- Run ------------------------------------------------------------------
    def start(self):
        if self._live is not None:  # pressed while the recording is played back
            self._skip = True
            return
        if not self.session.ready:
            return
        try:
            waveform, ao0_name, ao1_name = self.get_signal()
        except ValueError as err:
            show_error("Invalid input", err, self)
            return

        device, rate, chunks = self.session.device, self.clock_rate, queue.Queue()

        self._names = (ao0_name, ao1_name)
        self._chunks = chunks
        self._stop_grid()  # the live plot owns the figure (and the inputs) now
        self._live = LiveComparison(self.figure, self.canvas, waveform, rate, OVERSAMPLE,
                                    view=self.view(), grid=self._grid_um,
                                    sent_labels=(f"ao0 - {ao0_name}", f"ao1 - {ao1_name}"))
        self._set_view_buttons(False)  # the live plot is built for one view
        self.ui.results.setText("")
        self._duration = len(waveform) / rate
        self._prebuffer = min(int(PREBUFFER_S * rate * OVERSAMPLE), len(waveform) * OVERSAMPLE)
        self._t_last = None  # playback clock; None until playback starts
        self._skip = False   # set by the Run button to jump to the results
        # _poll reads worker.outcome once the worker has ended (no callbacks),
        # so the last recording pieces are always drawn before the results
        self._worker = Worker(lambda: run_loopback(device, waveform, rate, OVERSAMPLE,
                                                   on_chunk=chunks.put))
        self._worker.start()
        self.ui.runButton.setText("Waiting for data…")
        self.session.set_busy(True)
        self._poll_timer.start(POLL_MS)

    def wait(self):
        """Block until a running test has finished (used on shutdown)."""
        if self._worker is not None:
            self._poll_timer.stop()
            self._worker.join()
            self._worker = None
            self._live = None
            self.ui.runButton.setText("Run")
            self._set_view_buttons(True)
            self.session.set_busy(False)
        self._stop_grid()

    def _draw_live(self, recording_done):
        """Take the recording pieces from the worker and play the live plot
        forward: one output sample (slow motion) or the time since the last call."""
        live = self._live
        while True:
            try:
                live.add(self._chunks.get_nowait())
            except queue.Empty:
                break

        now = time.monotonic()
        if self._t_last is None:  # wait for enough data before starting
            if live.filled < self._prebuffer and not recording_done:
                return
            self._t_last = self._t_start = now  # playback starts here, at the first point
        elif LIVE_POINT_MS > 0:
            live.step(OVERSAMPLE)
        else:
            live.advance(now - self._t_last)
        self._t_last = now
        live.draw()

        if LIVE_POINT_MS > 0:
            # Per point: the setting, or the real pace if drawing is slower
            shown_points = live.shown // OVERSAMPLE
            pace = (now - self._t_start) / shown_points if shown_points else 0.0
            left = (1 - live.progress) * len(live.sent) * max(LIVE_POINT_MS / 1000, pace)
        else:
            left = self._duration * (1 - live.progress)
        text = f"Showing {live.progress:.0%} ({left:.0f} s left)"
        if recording_done:
            text += " – click to skip"
            self.ui.runButton.setEnabled(True)  # the button skips now
        self.ui.runButton.setText(text)

    def _poll(self):
        if self._worker is None:  # finished via wait()
            return
        t_poll = time.monotonic()
        # Check the worker before draining, so a finished worker's last
        # pieces are always in the queue when we drain it
        recording_done = not self._worker.is_alive()
        self._draw_live(recording_done)
        failed = recording_done and self._worker.outcome[0] == "error"
        playing = not failed and not self._skip and not self._live.caught_up
        if not recording_done or playing:  # still recording, or still playing back
            if LIVE_POINT_MS > 0:
                interval = LIVE_POINT_MS
            elif self._live.grid_view is not None:
                interval = GRID_LIVE_MS
            else:
                interval = POLL_MS
            spent_ms = (time.monotonic() - t_poll) * 1000  # drawing counts too
            self._poll_timer.start(max(1, round(interval - spent_ms)))  # whole ms
            return
        kind, value = self._worker.outcome
        self._worker = None
        self._live = None
        self.ui.runButton.setText("Run")
        self._set_view_buttons(True)
        self.session.set_busy(False)

        if kind == "error":
            title = "Invalid input" if isinstance(value, ValueError) else "myDAQ error"
            show_error(title, value, self)
        else:
            self._last = (value, *self._names)
            self.ui.results.setText(format_table(value))
        self._show_view()

    # --- Display --------------------------------------------------------------
    def _show_view(self):
        """Rebuild the plot for the selected view (not while a run draws live)."""
        if self._live is not None:
            return
        self._stop_grid()
        if self.view() == GRID:
            self._grid = GridPosition(self.figure, self.canvas, *self._grid_um)
            self.canvas.draw()
            self._poll_grid()
            return
        if self._last is None:
            self._show_placeholder()
            return
        result, ao0_name, ao1_name = self._last
        self.figure.clear()
        plot_comparison(self.figure, result, view=self.view(),
                        sent_labels=(f"ao0 - {ao0_name}", f"ao1 - {ao1_name}"))
        self.figure.tight_layout()
        self.canvas.draw()

    def _show_placeholder(self):
        self.figure.clear()
        ax = self.figure.add_subplot()
        ax.text(0.5, 0.5, "Connect a device and press Run to send the configured\n"
                          "signal and compare it with what comes back.",
                ha="center", va="center", color="#666", transform=ax.transAxes)
        ax.set_axis_off()
        self.canvas.draw()

    def _set_view_buttons(self, enabled):
        for button in self.view_group.buttons():
            button.setEnabled(enabled)

    def _sync_grid(self):
        """Measure ai0 / ai1 and put the green point there (idle Grid view)."""
        if self._grid is None or self._live is not None:
            return
        device = self.session.device
        if device is None:
            self._grid.set_volts(None, message="Not connected")
            return
        if self.session.busy:
            return  # another operation owns the device
        try:
            self._grid.set_volts(*device.measure())
        except Exception as err:
            self._grid.set_volts(None, message=f"Measurement failed: {err}")

    def _poll_grid(self):
        """Measure now and every GRID_POLL_MS while the idle grid is shown."""
        if self._grid is None:
            return
        self._sync_grid()
        self._grid_timer.start(GRID_POLL_MS)

    def _stop_grid(self):
        self._grid_timer.stop()
        self._grid = None

    def _update(self):
        self.ui.runButton.setEnabled(self.session.ready)
        self._sync_grid()
