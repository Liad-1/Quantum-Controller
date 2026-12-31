"""
Flipper Mirrors page of the Instruments tab: a scan for the mirrors plugged in,
and one MirrorPanel for each, around one shared FlipperSession.
Layout: app/gui/ui/flipper_page.ui.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from app.gui.flippers.mirror_panel import MirrorPanel
from app.gui.flippers.session import FlipperSession
from app.gui.qtbase import set_status
from app.gui.ui.ui_flipper_page import Ui_FlipperPage
from app.hardware.flipper import SIMULATED

NOT_FOUND = ("No flipper mirror found. Check that it is plugged in and has power, "
             "then scan again.")


class FlipperPage(QWidget):
    checked = Signal(bool, str)  # start-up scan ended: available, details

    def __init__(self, simulated=False, parent=None):
        """simulated: add simulated mirrors to the ones found (debug mode)."""
        super().__init__(parent)
        self.ui = ui = Ui_FlipperPage()
        ui.setupUi(self)
        self.panels = {}  # serial -> MirrorPanel
        self.session = FlipperSession(simulated, self)
        ui.scanButton.clicked.connect(lambda: self.session.scan())
        self.session.changed.connect(self._update)
        self._update()

    def startup(self):
        """Find and connect every mirror; then emit `checked`."""
        self.session.scan(lambda: self.checked.emit(bool(self._connected()),
                                                    self.ui.status.text()))

    def shutdown(self):
        """Free the mirrors; they stay where they are."""
        self.session.shutdown()

    def _connected(self):
        """The serial numbers of the real mirrors in use."""
        return [m.serial for m in self.session.mirrors
                if m.connected and m.serial not in SIMULATED]

    def _update(self):
        session, ui = self.session, self.ui
        mirrors = {mirror.serial: mirror for mirror in session.mirrors}
        for serial in set(self.panels) - set(mirrors):
            panel = self.panels.pop(serial)
            ui.mirrorsLayout.removeWidget(panel)
            panel.hide()
            panel.deleteLater()
        for i, (serial, mirror) in enumerate(mirrors.items()):
            if serial not in self.panels:
                self.panels[serial] = MirrorPanel(session, serial)
                ui.mirrorsLayout.insertWidget(i, self.panels[serial])
            self.panels[serial].show_state(mirror, enabled=not session.scanning)
        ui.scanButton.setEnabled(not session.scanning)
        self._show_status()

    def _show_status(self):
        session, label = self.session, self.ui.status
        connected = self._connected()
        failed = [m.serial for m in session.mirrors if not m.connected]
        if session.scanning:
            set_status(label, "Scanning for flipper mirrors…")
        elif session.error:
            set_status(label, f"Could not scan: {session.error}", warn=True)
        elif not session.scanned:
            set_status(label, "Not scanned yet")
        elif not connected and not failed:
            set_status(label, NOT_FOUND, warn=True)
        else:
            parts = []
            if connected:
                count = "1 mirror" if len(connected) == 1 else f"{len(connected)} mirrors"
                parts.append(f"{count} connected: {', '.join(connected)}")
            if failed:
                parts.append(f"Not usable: {', '.join(failed)}")
            set_status(label, ". ".join(parts), warn=bool(failed), ok=not failed)
