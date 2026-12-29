"""
LoopbackPanel: send the configured signal, record it back, show the result.

The test itself is app.hardware.loopback.run_loopback; this panel runs it in
a Worker thread, draws the recording live (LiveComparison), and then shows
the table of the final LoopbackResult.

The live view plays the recording back rather than drawing whatever has
arrived: the real mioDAQ delivers data in bursts (the first ~0.8 s is held
back to line up the recording), which would jump over whole scan lines.
Playback starts once PREBUFFER_S has arrived and then either
* shows one output sample every LIVE_POINT_MS (config.py, slow motion, so
  every point is seen; the Run button skips to the end once recording is
  done), or
* with LIVE_POINT_MS = 0, runs at the recording's own speed (a frame
  every GRID_LIVE_MS).

Run refuses a scan that needs more voltage than the outputs allow, with an error
message, before anything is sent.

Stop ends the signal early, with the outputs at 0 V, and shows no results. It
works while the signal is being sent; after that there is nothing to stop.

The scan needs both axes, X and Y (scan_axes.py): if the waveform generator
has no channel for one of them, the panel is greyed out. With two outputs that
leaves X on ao0 and Y on ao1, the order of the signal's columns.

The panel shows the ports of the connected generator: the output of each axis,
the input that records it back (MIODAQ_INPUTS) with its wiring, and the
voltages read there now.

At every step of the scan, so once per pixel, the generator also pulses the
digital line STEP_PULSE_LINE (miodaq.step_pulses). With a Time Tagger the photons
of each pixel are counted from its pulse on (photon_panel.py), and each pixel
appears as the green point reaches it. It stays until the next run or a new scan, without the green point.
Layout: app/gui/ui/loopback_panel.ui.
"""

import queue
import threading
import time

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QGroupBox

from app.config import LIVE_POINT_MS, STEP_PULSE_LINE
from app.gui.qtbase import Worker, show_error
from app.gui.ui.ui_loopback_panel import Ui_LoopbackPanel
from app.hardware.loopback import format_table, run_loopback
from app.hardware.miodaq import Stopped, wiring
from app.hardware.scan_axes import AXES, axis_channels, from_inputs, input_channels
from app.plotting.compare import GRID, GridPosition, LiveComparison
from app.waveforms.raster import check_scan_fits, get_scan, scan_rate
from app.waveforms.signals import SCAN_SIGNALS

OVERSAMPLE = 10  # AI samples recorded per AO sample
POLL_MS = 100    # delay before the first look for recorded data
GRID_LIVE_MS = 16   # real-time Grid playback: one frame per 60 Hz screen refresh
                    # (it only blits the point, ~4 ms)
COUNTS_MS = 100     # how often the photon counts are read (less than PREBUFFER_S)
PREBUFFER_S = 0.3   # recording to have in hand before live playback starts
GRID_POLL_MS = 200  # how often the idle grid measures X / Y


def _timer(parent, slot):
    """A precise single-shot timer; start(ms) (re)arms it, stop() cancels it."""
    timer = QTimer(parent)
    timer.setSingleShot(True)
    timer.setTimerType(Qt.TimerType.PreciseTimer)
    timer.timeout.connect(slot)
    return timer


class LoopbackPanel(QGroupBox):
    def __init__(self, session, get_signal, photons, figure, canvas, parent=None):
        """
        get_signal : callable -> (waveform (N, 2), ao0_name, ao1_name)
        photons : the PhotonPanel, which counts the photons of the scan
        figure, canvas : where the result is plotted
        """
        super().__init__(parent)
        self.ui = ui = Ui_LoopbackPanel()
        ui.setupUi(self)
        self.session = session
        self.get_signal = get_signal
        self.photons = photons
        self.figure, self.canvas = figure, canvas
        self._worker = None   # Worker while a test runs
        self._stop = threading.Event()  # set to end the running test early
        self._chunks = queue.Queue()  # recording pieces from the worker thread
        self._live = None             # LiveComparison while running
        self._grid = None             # GridPosition while the idle grid is shown
        self._axes_note = False       # results shows that X or Y has no channel
        self._poll_timer = _timer(self, self._poll)
        self._grid_timer = _timer(self, self._poll_grid)

        ui.runButton.clicked.connect(self.start)
        ui.stopButton.clicked.connect(self.stop)
        session.subscribe(self._update)
        self.load_scan()
        self._update()

    def load_scan(self):
        """Show the grid of the scan in config.py (not while a test runs)."""
        self.photons.clear()  # an image of the old scan
        _, x_um, y_um, _, _ = get_scan()
        self._grid_um = (x_um, y_um)  # scan grid pixel positions (µm)
        self._show_grid()

    # --- Run ------------------------------------------------------------------
    def start(self):
        if self._live is not None:  # pressed while the recording is played back
            self._skip = True
            return
        if not self.session.ready or not self._has_axes():
            return
        try:
            waveform, *names = self.get_signal()
            scan = all(name in SCAN_SIGNALS for name in names)
            if scan:  # else the device checks it
                check_scan_fits(waveform)
        except ValueError as err:
            show_error("Invalid input", err, self)
            return

        device, rate, chunks = self.session.device, scan_rate(), queue.Queue()
        stop = threading.Event()
        self.photons.clear()
        if scan and self.photons.wanted() and not self._start_photons(waveform, rate):
            return

        self._chunks, self._stop = chunks, stop
        self._stop_grid()  # the live plot owns the figure (and the inputs) now
        self._live = LiveComparison(self.figure, self.canvas, waveform, rate, OVERSAMPLE,
                                    view=GRID, grid=self._grid_um)
        self.ui.results.setText("")
        self._duration = len(waveform) / rate
        self._prebuffer = min(int(PREBUFFER_S * rate * OVERSAMPLE), len(waveform) * OVERSAMPLE)
        self._t_last = None  # playback clock; None until playback starts
        self._t_counts = 0.0  # when the photon counts were last read
        self._skip = False   # set by the Run button to jump to the results
        # _poll reads worker.outcome once the worker has ended (no callbacks),
        # so the last recording pieces are always drawn before the results
        self._worker = Worker(lambda: run_loopback(device, waveform, rate, OVERSAMPLE,
                                                   on_chunk=chunks.put, stop=stop,
                                                   pulse_line=STEP_PULSE_LINE))
        self._worker.start()
        self.ui.runButton.setText("Waiting for data…")
        self.ui.stopButton.setEnabled(True)
        self.session.set_busy(True)
        self._poll_timer.start(POLL_MS)

    def _start_photons(self, waveform, rate):
        """Get the Time Tagger ready; returns False, with an error message, if it
        can't count."""
        try:
            # LOW first: the line's first level must not count as a pulse
            self.session.device.set_do(STEP_PULSE_LINE, False)
        except Exception as err:
            self.session.check(err)
            show_error("Waveform generator error", err, self)
            return False
        try:
            self.photons.start(waveform, rate, self._grid_um)
        except ValueError as err:
            show_error("Invalid input", err, self)
            return False
        except Exception as err:
            show_error("Time Tagger error", err, self)
            return False
        return True

    def stop(self):
        """End the running signal; _poll tidies up once the outputs are at 0 V."""
        if self._worker is None:
            return
        self._stop.set()
        self.ui.stopButton.setEnabled(False)
        self.ui.results.setText("Stopping…")

    def wait(self):
        """Stop a running test and block until it has ended (used on shutdown)."""
        if self._worker is not None:
            self.stop()
            self._poll_timer.stop()
            self._worker.join()
            kind, value = self._worker.outcome
            self._worker = None
            self.photons.finish(complete=False)
            if kind == "error":
                self.session.check(value)
            self._live = None
            self.ui.results.setText("")
            self.ui.runButton.setText("Run")
            self.session.set_busy(False)
        self._stop_grid()

    def _draw_live(self, live, recording_done):
        """Take the recording pieces from the worker and play the live plot
        forward: one output sample (slow motion) or the time since the last call."""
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
        if now - self._t_counts >= COUNTS_MS / 1000:
            self._t_counts = now
            self.photons.update()
        if self.photons.show_until(live.shown_s):
            live.grid_view.set_image(self.photons.image)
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
            self.ui.stopButton.setEnabled(False)  # the signal has ended
            text += " – click to skip"
            self.ui.runButton.setEnabled(True)  # the button skips now
        self.ui.runButton.setText(text)

    def _poll(self):
        live = self._live
        if self._worker is None or live is None:  # finished via wait()
            return
        t_poll = time.monotonic()
        # Check the worker before draining, so a finished worker's last
        # pieces are always in the queue when we drain it
        recording_done = not self._worker.is_alive()
        self._draw_live(live, recording_done)
        failed = recording_done and self._worker.outcome[0] == "error"
        # Stop pressed just as the signal ended: don't play the rest back
        skip = self._skip or self._stop.is_set()
        playing = not failed and not skip and not live.caught_up
        if not recording_done or playing:  # still recording, or still playing back
            if LIVE_POINT_MS > 0:
                interval = LIVE_POINT_MS
            else:
                interval = GRID_LIVE_MS
            spent_ms = (time.monotonic() - t_poll) * 1000  # drawing counts too
            self._poll_timer.start(max(1, round(interval - spent_ms)))  # whole ms
            return
        kind, value = self._worker.outcome
        self._worker = None
        self._live = None
        self.photons.finish(complete=kind == "ok")
        self.ui.runButton.setText("Run")
        self.ui.stopButton.setEnabled(False)
        if kind == "error":
            self.session.check(value)
        self.session.set_busy(False)

        if isinstance(value, Stopped):
            self.ui.results.setText("Stopped. Outputs set to 0 V.")
        elif kind == "error":
            self.ui.results.setText("")
            title = "Invalid input" if isinstance(value, ValueError) else "Waveform generator error"
            show_error(title, value, self)
        else:
            self.ui.results.setText(format_table(value))
        self._show_grid()

    # --- Display --------------------------------------------------------------
    def _show_grid(self):
        """Show the idle grid, which follows the measured position."""
        self._stop_grid()
        self._grid = GridPosition(self.figure, self.canvas, *self._grid_um)
        if self.photons.image is not None:
            self._grid.set_image(self.photons.image)
            self._grid.hide_point()
        self.canvas.draw()
        self._poll_grid()

    def _sync_grid(self):
        """Measure X / Y and put the green point there (idle grid)."""
        if self._grid is None or self._live is not None:
            return
        device = self.session.device
        if device is None:
            self._grid.set_volts(None, message="Not connected")
            self.ui.inputStatus.setText("")
            return
        if not self._has_axes():
            self._grid.set_volts(None, message=self._missing_axes_text())
            self.ui.inputStatus.setText("")
            return
        if self.session.busy:
            return  # another operation owns the device
        try:
            axes = axis_channels(device.ao_channels)
            x, y = from_inputs(axes, device.measure())
        except Exception as err:
            self.ui.inputStatus.setText("")
            # If it was lost, check() has already updated the grid
            if not self.session.check(err):
                self._grid.set_volts(None, message=f"Measurement failed: {err}")
            return
        self._grid.set_volts(x, y)
        inputs = input_channels(axes, device.ai_channels)
        self.ui.inputStatus.setText(f"Inputs now: X ({inputs['X']}) = {x:+.4f} V, "
                                    f"Y ({inputs['Y']}) = {y:+.4f} V")

    def _poll_grid(self):
        """Measure now and every GRID_POLL_MS while the idle grid is shown."""
        if self._grid is None:
            return
        self._sync_grid()
        self._grid_timer.start(GRID_POLL_MS)

    def _stop_grid(self):
        self._grid_timer.stop()
        self._grid = None

    def _has_axes(self):
        """Whether the connected device has a channel for both X and Y
        (True with no device: then nothing is missing yet)."""
        device = self.session.device
        return device is None or None not in axis_channels(device.ao_channels).values()

    def _missing_axes_text(self):
        device = self.session.device
        axes = axis_channels(device.ao_channels)
        missing = " and ".join(axis for axis in AXES if axes[axis] is None)
        return f"The mioDAQ has no analog output for {missing}."

    def _show_channels(self):
        """The ports of the connected generator: X: ao0 → ai6, ..., and its wiring."""
        device = self.session.device
        if device is None:
            self.ui.channels.setText("Connect a waveform generator to see its ports.")
            return
        axes = axis_channels(device.ao_channels)
        inputs = input_channels(axes, device.ai_channels)
        routes = ", ".join(f"{axis}: {axes[axis]} → {inputs[axis]}" for axis in AXES
                           if axes[axis] is not None)
        self.ui.channels.setText(f"mioDAQ: {routes or 'no outputs'}\n"
                                 f"Wiring: {wiring()}\n"
                                 f"Pulse at every step: {STEP_PULSE_LINE}")

    def _update(self):
        self._show_channels()
        has_axes = self._has_axes()
        # Greyed out without both axes; a running test keeps it usable to stop
        self.setEnabled(has_axes or self._worker is not None)
        self.ui.runButton.setEnabled(self.session.ready and has_axes)
        if not has_axes and self._worker is None:
            self.ui.results.setText(self._missing_axes_text())
            self._axes_note = True
        elif has_axes and self._axes_note:  # a device with both connected since
            self.ui.results.setText("")
            self._axes_note = False
        self._sync_grid()
