"""
Signal configuration (shown with --debug, in the Analog outputs of
Instruments > Waveform Generator): choose the signal sent to ao0 and ao1 and
a test; the plot updates as you go.

It is also the source of the signal that the Imaging page sends
(build_waveform), and of what the Waveform Generator plays in debug mode, so
the main window always builds it, shown or not. Until something is changed
here that signal is the scan set in config.py or on the Imaging page (load_scan).

Typed values (amplitude, frequency, offset, time window) apply on Enter.
Layout: app/gui/ui/signal_tab.ui.
"""

import math

import numpy as np
from PySide6.QtWidgets import QButtonGroup, QRadioButton, QWidget

from app import config
from app.config import RASTER_DIRECTION
from app.gui.channel_panel import ChannelPanel
from app.gui.qtbase import set_status, show_error
from app.gui.ui.ui_signal_tab import Ui_SignalTab
from app.hardware.miodaq import AO_LIMIT_V
from app.plotting.ao_outputs import plot_ao_outputs
from app.plotting.beam_path import plot_beam_path
from app.waveforms.raster import get_scan, scan_rate
from app.waveforms.signals import PATTERNS, SCAN_X, SCAN_Y, signal_options

TESTS = {
    "time": "Outputs vs time",
    "path": "Beam path (X-Y)",
}


class SignalTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_SignalTab()
        ui.setupUi(self)

        self.pattern_group = QButtonGroup(self)
        for pattern in PATTERNS:
            button = QRadioButton(pattern.capitalize())
            button.setProperty("value", pattern)
            button.setChecked(pattern == config.SCAN_PATTERN)
            ui.patternLayout.addWidget(button)
            self.pattern_group.addButton(button)
        self.pattern_group.buttonClicked.connect(lambda _button: self._on_pattern_change())
        ui.manual.toggled.connect(lambda _checked: self._update_manual())

        # Channels start locked on Scan X / Scan Y (manual mode off)
        self.ao0 = ChannelPanel("ao0  (FSM X)", SCAN_X, [SCAN_X], enabled=False,
                                on_change=self.run, on_enter=self.run)
        self.ao1 = ChannelPanel("ao1  (FSM Y)", SCAN_Y, [SCAN_Y], enabled=False,
                                on_change=self.run, on_enter=self.run)
        ui.channelsLayout.addWidget(self.ao0)
        ui.channelsLayout.addWidget(self.ao1)

        self.test_group = QButtonGroup(self)
        for key, label in TESTS.items():
            button = QRadioButton(label)
            button.setProperty("value", key)
            button.setChecked(key == "time")
            ui.testChoicesLayout.addWidget(button)
            self.test_group.addButton(button)
        self.test_group.buttonClicked.connect(lambda _button: self._on_test_change())

        ui.tWindow.returnPressed.connect(self.run)

        self.figure, self.canvas = ui.plot.figure, ui.plot.canvas
        self._update_test_state()
        self._default_window = ui.tWindow.text()
        self.load_scan()

    def load_scan(self):
        """Build the scan set in config.py, at the start and when it has changed."""
        # Both scan patterns are built up front; they share size and timing.
        self.scans = {}
        for pattern in PATTERNS:
            self.scans[pattern], _, _, self.n_fast, self.n_slow = get_scan(pattern)
        for button in self.pattern_group.buttons():
            button.setChecked(button.property("value") == config.SCAN_PATTERN)
        n_samples = len(self.scans[PATTERNS[0]])
        self.ui.scanInfo.setText(f"Scan: {self.n_fast} x {self.n_slow} px, "
                                 f"{n_samples} samples @ {scan_rate():g} Hz, "
                                 f"fast axis {RASTER_DIRECTION.upper()}")
        if self.ui.tWindow.text() == self._default_window:  # not the user's own
            self._default_window = f"{5 * (self.n_fast + 2) / scan_rate():.3f}"  # five scan lines
            self.ui.tWindow.setText(self._default_window)
        self.run()

    # --- state ------------------------------------------------------------------
    def pattern(self):
        return self.pattern_group.checkedButton().property("value")

    def test(self):
        return self.test_group.checkedButton().property("value")

    def _update_manual(self):
        """Lock the channels on Scan X / Scan Y, or unlock them (manual)."""
        manual = self.ui.manual.isChecked()
        # In manual mode each channel chooses its own pattern
        for button in self.pattern_group.buttons():
            button.setEnabled(not manual)
        options = signal_options(fast_axis=RASTER_DIRECTION)
        for panel, auto_signal in ((self.ao0, SCAN_X), (self.ao1, SCAN_Y)):
            panel.set_manual(manual, options, self.pattern(), auto_signal)
        self.run()

    def set_locked(self, locked):
        """Lock the signal (e.g. while it plays); the test and plot stay usable."""
        self.ui.scanBox.setEnabled(not locked)
        for panel in (self.ao0, self.ao1):
            panel.setEnabled(panel.enabled and not locked)  # enabled: manual mode

    def _on_pattern_change(self):
        config.SCAN_PATTERN = self.pattern()  # until the app closes: not saved
        self.run()

    def _on_test_change(self):
        self._update_test_state()
        self.run()

    def _update_test_state(self):
        self.ui.tWindow.setEnabled(self.test() == "time")

    def build_waveform(self):
        """
        The signal currently configured: (waveform (N, 2), ao0_name, ao1_name).
        Raises ValueError on invalid parameters.
        """
        pattern = self.pattern()
        ao0 = self.ao0.build(self.scans, scan_rate(), pattern)
        ao1 = self.ao1.build(self.scans, scan_rate(), pattern)
        return np.column_stack([ao0, ao1]), self.ao0.signal(), self.ao1.signal()

    def time_window(self):
        """Seconds shown on the time axis, None (empty) for all; ValueError if not positive."""
        text = self.ui.tWindow.text().strip()
        if not text:
            return None
        try:
            seconds = float(text)
        except ValueError:
            raise ValueError(f"'{text}' is not a valid time window")
        if not (math.isfinite(seconds) and seconds > 0):  # float() accepts "nan" and "inf"
            raise ValueError(f"The time window must be a positive number, not '{text}'")
        return seconds

    def run(self):
        try:
            waveform, ao0_name, ao1_name = self.build_waveform()
            t_window = self.time_window()
        except ValueError as err:
            show_error("Invalid input", err, self)
            return
        ao0, ao1 = waveform[:, 0], waveform[:, 1]

        self.figure.clear()
        ax = self.figure.add_subplot()
        if self.test() == "time":
            plot_ao_outputs(ax, waveform, scan_rate(), t_window=t_window,
                            ao0_label=f"ao0 - {ao0_name}", ao1_label=f"ao1 - {ao1_name}")
        else:
            plot_beam_path(ax, waveform, title=f"Beam path: ao0 = {ao0_name}, ao1 = {ao1_name}")
        self.figure.tight_layout()
        self.canvas.draw()

        peak = np.abs(waveform).max()
        text = (f"ao0: {ao0.min():+.3f} to {ao0.max():+.3f} V\n"
                f"ao1: {ao1.min():+.3f} to {ao1.max():+.3f} V\n"
                f"Duration: {len(waveform) / scan_rate():.2f} s")
        warn = peak > AO_LIMIT_V
        if warn:
            text += (f"\n\nWARNING: {peak:.2f} V exceeds the ±{AO_LIMIT_V:g} V output limit;"
                     " Run will refuse it")
        set_status(self.ui.status, text, warn=warn)
