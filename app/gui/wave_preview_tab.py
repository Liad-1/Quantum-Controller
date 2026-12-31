"""
Wave Preview: choose a scan signal in the list and see its first lines. It
only shows them: nothing is sent, and no instrument is needed.

The signals are those of the scan in use (config.py, or as set on the Imaging
page). Each has its own pattern, so the Serpentine box there changes nothing here.
Drawn only while the tab is shown; load_scan() on a hidden tab waits until then.
Layout: app/gui/ui/wave_preview_tab.ui.
"""

import numpy as np
from PySide6.QtWidgets import QWidget

from app import config
from app.gui.qtbase import set_status
from app.gui.ui.ui_wave_preview_tab import Ui_WavePreviewTab
from app.hardware.miodaq import AO_LIMIT_V
from app.plotting.wave import plot_wave
from app.waveforms.raster import get_scan, scan_rate
from app.waveforms.signals import (RASTER, RASTER_X, RASTER_Y, SCAN_SIGNALS, SCAN_X, SCAN_Y,
                                   SERPENTINE_X, SERPENTINE_Y, make_signal)

LINES_SHOWN = 5  # a whole scan would look like a solid block

# Fast axis -> signals in the list. The slow axis is the same in both patterns.
WAVES_SHOWN = {
    "x": [RASTER_X, SCAN_Y, SERPENTINE_X],
    "y": [RASTER_Y, SCAN_X, SERPENTINE_Y],
}


class WavePreviewTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_WavePreviewTab()
        ui.setupUi(self)
        self.figure, self.canvas = ui.plot.figure, ui.plot.canvas
        self.figure.set_layout_engine("constrained")  # also fits after a resize
        self._outdated = True
        ui.waves.addItems(WAVES_SHOWN[config.RASTER_DIRECTION])
        ui.waves.setCurrentRow(0)
        ui.waves.currentRowChanged.connect(lambda _row: self.load_scan())

    def load_scan(self):
        """Show the scan set in config.py, now or when the tab is next shown."""
        self._outdated = True
        if self.isVisible():
            self._draw()

    def showEvent(self, event):
        super().showEvent(event)
        if self._outdated:
            self._draw()

    def _draw(self):
        name = self.ui.waves.currentItem().text()
        pattern = SCAN_SIGNALS[name][1] or RASTER
        scan, _, _, n_fast, n_slow = get_scan(pattern)
        rate = scan_rate()
        volts = make_signal(name, {pattern: scan}, rate, pattern)
        lines = min(LINES_SHOWN, n_slow)

        self.figure.clear()
        plot_wave(self.figure.add_subplot(), volts[:lines * len(volts) // n_slow], rate,
                  title=f"{name} - first {lines} of {n_slow} lines")
        self.ui.plot.toolbar.update()  # Home goes back to this signal, not the last one
        self.canvas.draw_idle()
        self._outdated = False

        peak = np.abs(volts).max()
        text = (f"{n_fast} px per line, {n_slow} lines\n"
                f"{config.EXPOSURE_MS:g} ms per pixel\n"
                f"Whole scan: {volts.min():+.3f} to {volts.max():+.3f} V, "
                f"{len(volts) / rate:.2f} s")
        warn = bool(peak > AO_LIMIT_V)
        if warn:
            text += f"\n\nWARNING: {peak:.2f} V exceeds the ±{AO_LIMIT_V:g} V output limit"
        set_status(self.ui.status, text, warn=warn)
