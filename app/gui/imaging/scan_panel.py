"""
ScanPanel: the size of the scan and of its steps (SCAN_SIZE and STEP_SIZE), and
the exposure time per pixel (EXPOSURE_MS): how long each step is held. The
Serpentine box sets the pattern (SCAN_PATTERN): every other line backwards.

Enter or Apply checks the values, makes them the scan of the whole app and
saves them in settings.toml in the user data folder, so the next start uses
them too. The Serpentine box does the same at once, and leaves typed values that are
not applied yet alone. `changed` then tells the others to load the new scan. Values that
can't be used are refused with a red message and change nothing. Locked while
the waveform generator is busy.
Layout: app/gui/ui/scan_panel.ui.
"""

import math

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QGroupBox

from app import config
from app.gui.qtbase import set_status
from app.gui.ui.ui_scan_panel import Ui_ScanPanel
from app.settings import EXPOSURE_RANGE_MS, save_setting
from app.waveforms.raster import ScanConfigError, check_scan_fits, get_scan, scan_rate
from app.waveforms.signals import RASTER, SERPENTINE

MAX_PIXELS = 1_000_000  # a tiny step would fill the memory; 40 min at 2.5 ms per pixel


class ScanPanel(QGroupBox):
    changed = Signal()  # config.SCAN_SIZE, STEP_SIZE, EXPOSURE_MS or SCAN_PATTERN is new

    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_ScanPanel()
        ui.setupUi(self)
        self.session = session
        self.size_entries = [ui.sizeX, ui.sizeY]
        self.step_entries = [ui.stepX, ui.stepY]
        for entry in [*self.size_entries, *self.step_entries, ui.exposure]:
            entry.returnPressed.connect(self.apply)
            entry.textEdited.connect(lambda _text: set_status(
                ui.scanStatus, "Press Enter or Apply to use the new values."))
        ui.applyButton.clicked.connect(self.apply)
        ui.serpentine.clicked.connect(self._set_serpentine)
        session.subscribe(self._update)
        self._show(get_scan())
        self.show_pattern()
        self._update()

    def _read(self):
        """(size, step, exposure, scan) as typed. Raises ValueError if they can't be used."""
        try:
            size, step = ([float(entry.text()) for entry in entries]
                          for entries in (self.size_entries, self.step_entries))
        except ValueError:
            raise ValueError("The sizes must be numbers in µm, e.g. 5 and 0.1.") from None
        try:
            exposure = float(self.ui.exposure.text())
        except ValueError:
            raise ValueError("The exposure time must be a number in ms, e.g. 2.5.") from None
        shortest, longest = EXPOSURE_RANGE_MS
        if not shortest <= exposure <= longest:  # also true for nan
            raise ValueError(f"The exposure time must be {shortest:g} to {longest:g} ms.")
        if not all(math.isfinite(v) and v > 0 for v in size + step):
            raise ValueError("The sizes must be above 0.")
        if any(st > si for si, st in zip(size, step)):
            raise ValueError("A step can't be larger than the scan.")
        if math.prod(si / st + 1 for si, st in zip(size, step)) > MAX_PIXELS:
            raise ValueError(f"Too many pixels (at most {MAX_PIXELS:,}): "
                             "use a larger step or a smaller scan.")
        try:
            scan = get_scan(scan_size=size, step_size=step)
            check_scan_fits(scan[0])
        except ScanConfigError as err:  # without where to edit it: that is here
            raise ValueError(str(err).split("\n\n")[0]) from err
        return size, step, exposure, scan

    def apply(self):
        if self.session.busy:
            return
        try:
            size, step, exposure, scan = self._read()
        except ValueError as err:
            set_status(self.ui.scanStatus, str(err), warn=True)
            return
        config.SCAN_SIZE, config.STEP_SIZE, config.EXPOSURE_MS = size, step, exposure
        self._show(scan)
        self._save(SCAN_SIZE=size, STEP_SIZE=step, EXPOSURE_MS=exposure)
        self.changed.emit()

    def _set_serpentine(self, checked):
        config.SCAN_PATTERN = SERPENTINE if checked else RASTER
        self._save(SCAN_PATTERN=config.SCAN_PATTERN)
        self.changed.emit()

    def _save(self, **values):
        try:
            for name, value in values.items():
                save_setting(name, value)
        except (OSError, ValueError) as err:
            set_status(self.ui.scanStatus,
                       f"In use, but not saved for the next start: {err}", warn=True)

    def show_pattern(self):
        """Show the pattern in use (the signal configuration can change it too)."""
        self.ui.serpentine.setChecked(config.SCAN_PATTERN == SERPENTINE)

    def _show(self, scan):
        """Show the scan in use."""
        for entries, values in ((self.size_entries, config.SCAN_SIZE),
                                (self.step_entries, config.STEP_SIZE)):
            for entry, value in zip(entries, values):
                entry.setText(f"{value:.10g}")
        self.ui.exposure.setText(f"{config.EXPOSURE_MS:.10g}")
        waveform, x_um, y_um, _, _ = scan
        seconds = len(waveform) / scan_rate()
        duration = f"{seconds:.1f}" if seconds >= 1 else f"{seconds:.2g}"
        set_status(self.ui.scanStatus, f"{len(x_um)} × {len(y_um)} pixels, "
                                       f"{duration} s per scan")

    def _update(self):
        self.setEnabled(not self.session.busy)
