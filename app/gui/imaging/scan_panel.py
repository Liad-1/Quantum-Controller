"""
ScanPanel: the size of the scan and of its steps (SCAN_SIZE and STEP_SIZE).

Enter or Apply checks the four values, makes them the scan of the whole app and
saves them in settings.toml in the user data folder, so the next start uses
them too. `changed` then tells the others to load the new scan. Values that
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
from app.settings import save_setting
from app.waveforms.raster import ScanConfigError, check_scan_fits, get_scan

MAX_PIXELS = 1_000_000  # a tiny step would fill the memory; 40 min at 400 samples/s


class ScanPanel(QGroupBox):
    changed = Signal()  # config.SCAN_SIZE and STEP_SIZE have new values

    def __init__(self, session, clock_rate, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_ScanPanel()
        ui.setupUi(self)
        self.session = session
        self.clock_rate = clock_rate
        self.size_entries = [ui.sizeX, ui.sizeY]
        self.step_entries = [ui.stepX, ui.stepY]
        for entry in self.size_entries + self.step_entries:
            entry.returnPressed.connect(self.apply)
            entry.textEdited.connect(lambda _text: set_status(
                ui.scanStatus, "Press Enter or Apply to use the new values."))
        ui.applyButton.clicked.connect(self.apply)
        session.subscribe(self._update)
        self._show(get_scan())
        self._update()

    def _read(self):
        """(size, step, scan) as typed. Raises ValueError if they can't be used."""
        try:
            size, step = ([float(entry.text()) for entry in entries]
                          for entries in (self.size_entries, self.step_entries))
        except ValueError:
            raise ValueError("The sizes must be numbers in µm, e.g. 5 and 0.1.") from None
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
        return size, step, scan

    def apply(self):
        if self.session.busy:
            return
        try:
            size, step, scan = self._read()
        except ValueError as err:
            set_status(self.ui.scanStatus, str(err), warn=True)
            return
        config.SCAN_SIZE, config.STEP_SIZE = size, step
        self._show(scan)
        try:
            save_setting("SCAN_SIZE", size)
            save_setting("STEP_SIZE", step)
        except (OSError, ValueError) as err:
            set_status(self.ui.scanStatus,
                       f"In use, but not saved for the next start: {err}", warn=True)
        self.changed.emit()

    def _show(self, scan):
        """Show the scan in use."""
        for entries, values in ((self.size_entries, config.SCAN_SIZE),
                                (self.step_entries, config.STEP_SIZE)):
            for entry, value in zip(entries, values):
                entry.setText(f"{value:.10g}")
        waveform, x_um, y_um, _, _ = scan
        set_status(self.ui.scanStatus, f"{len(x_um)} × {len(y_um)} pixels, "
                                       f"{len(waveform) / self.clock_rate:.1f} s per scan")

    def _update(self):
        self.setEnabled(not self.session.busy)
