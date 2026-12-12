"""
Quantum Controller GUI for the myDAQ analog outputs.

Tabs:
  * Signal Configuration - choose the signal sent to ao0 and ao1 and a test;
    the plot updates as you go.
  * Output Test          - connect to the myDAQ, set ao0 / ao1 by hand, and
    send the configured signal while recording it back for comparison.
  * MicroScope           - connect to the Nikon TE2000, run every
    instrument's write command and read back all properties.

Typed values (amplitude, frequency, offset, time window) apply on Enter.
The plot appears in the window (with zoom/pan toolbar).
Layout: app/gui/ui/main_window.ui.

Run from the project root:

    python -m app.gui.app
"""

import sys

import numpy as np
from PySide6.QtWidgets import QApplication, QButtonGroup, QMainWindow, QRadioButton

from app.config import CLOCK_RATE, RASTER_DIRECTION, SCAN_PATTERN
from app.gui.channel_panel import ChannelPanel
from app.gui.microscope import MicroscopeTab
from app.gui.output_test import OutputTestTab
from app.gui.qtbase import STYLESHEET, set_status, show_error
from app.gui.ui.ui_main_window import Ui_MainWindow
from app.hardware.mydaq import AO_LIMIT_V
from app.plotting.ao_outputs import plot_ao_outputs
from app.plotting.beam_path import plot_beam_path
from app.waveforms.raster import get_scan
from app.waveforms.signals import PATTERNS, SCAN_X, SCAN_Y, signal_options

TESTS = {
    "time": "Outputs vs time",
    "path": "Beam path (X-Y)",
}


class App(QMainWindow):
    def __init__(self, auto_connect=True):
        """auto_connect: connect the myDAQ and the microscope once the window
        is up (tests pass False so they never touch the hardware)."""
        super().__init__()
        self.ui = ui = Ui_MainWindow()
        ui.setupUi(self)

        # Both scan patterns are built up front; they share size and timing.
        self.scans = {}
        for pattern in PATTERNS:
            self.scans[pattern], _, _, self.n_fast, self.n_slow = get_scan(pattern)
        n_samples = len(self.scans[PATTERNS[0]])

        # --- Tabs -------------------------------------------------------------
        self.output_tab = OutputTestTab(get_signal=self.build_waveform, clock_rate=CLOCK_RATE,
                                        auto_connect=auto_connect)
        ui.tabs.addTab(self.output_tab, "Output Test")
        self.scope_tab = MicroscopeTab(auto_connect=auto_connect)
        ui.tabs.addTab(self.scope_tab, "MicroScope")

        # --- Signal Configuration: controls -----------------------------------
        ui.scanInfo.setText(f"Scan: {self.n_fast} x {self.n_slow} px, "
                            f"{n_samples} samples @ {CLOCK_RATE} Hz, "
                            f"fast axis {RASTER_DIRECTION.upper()}")

        self.pattern_group = QButtonGroup(self)
        for pattern in PATTERNS:
            button = QRadioButton(pattern.capitalize())
            button.setProperty("value", pattern)
            button.setChecked(pattern == SCAN_PATTERN)
            ui.patternLayout.addWidget(button)
            self.pattern_group.addButton(button)
        self.pattern_group.buttonClicked.connect(lambda _button: self.run())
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

        default_window = 5 * (self.n_fast + 2) / CLOCK_RATE  # five scan lines
        ui.tWindow.setText(f"{default_window:.3f}")
        ui.tWindow.returnPressed.connect(self.run)

        self.figure, self.canvas = ui.plot.figure, ui.plot.canvas
        self._update_test_state()
        self.run()

    # --- state ------------------------------------------------------------------
    def pattern(self):
        return self.pattern_group.checkedButton().property("value")

    def test(self):
        return self.test_group.checkedButton().property("value")

    def closeEvent(self, event):
        # Never leave voltage on the outputs (or COM4 held) when the app closes
        self.output_tab.shutdown()
        self.scope_tab.shutdown()
        super().closeEvent(event)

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
        ao0 = self.ao0.build(self.scans, CLOCK_RATE, pattern)
        ao1 = self.ao1.build(self.scans, CLOCK_RATE, pattern)
        return np.column_stack([ao0, ao1]), self.ao0.signal(), self.ao1.signal()

    def run(self):
        try:
            waveform, ao0_name, ao1_name = self.build_waveform()
            t_text = self.ui.tWindow.text().strip()
            t_window = float(t_text) if t_text else None
        except ValueError as err:
            show_error("Invalid input", err, self)
            return
        ao0, ao1 = waveform[:, 0], waveform[:, 1]

        self.figure.clear()
        ax = self.figure.add_subplot()
        if self.test() == "time":
            plot_ao_outputs(ax, waveform, CLOCK_RATE, t_window=t_window,
                            ao0_label=f"ao0 - {ao0_name}", ao1_label=f"ao1 - {ao1_name}")
        else:
            plot_beam_path(ax, waveform, title=f"Beam path: ao0 = {ao0_name}, ao1 = {ao1_name}")
        self.figure.tight_layout()
        self.canvas.draw()

        peak = np.abs(waveform).max()
        text = (f"ao0: {ao0.min():+.3f} to {ao0.max():+.3f} V\n"
                f"ao1: {ao1.min():+.3f} to {ao1.max():+.3f} V\n"
                f"Duration: {len(waveform) / CLOCK_RATE:.2f} s")
        warn = peak > AO_LIMIT_V
        if warn:
            text += (f"\n\nWARNING: {peak:.2f} V exceeds the ±{AO_LIMIT_V:g} V output limit;"
                     " Run will refuse it")
        set_status(self.ui.status, text, warn=warn)


def make_application(argv=None):
    """The QApplication with the app-wide style (reuses a running one)."""
    app = QApplication.instance() or QApplication(argv if argv is not None else sys.argv)
    app.setStyleSheet(STYLESHEET)
    return app


if __name__ == "__main__":
    qt_app = make_application()
    window = App()
    window.show()
    sys.exit(qt_app.exec())
