"""
ConnectPanel: find a Time Tagger (in debug mode also a simulated
one) and connect.
Layout: app/gui/ui/device_panel.ui (the same as the mioDAQ's).
"""

from PySide6.QtWidgets import QGroupBox

from app.gui.qtbase import set_status
from app.gui.ui.ui_device_panel import Ui_DevicePanel
from app.hardware.timetagger import SIMULATED


class ConnectPanel(QGroupBox):
    def __init__(self, session, simulated=False, parent=None):
        """simulated: offer a simulated Time Tagger too (debug mode)."""
        super().__init__(parent)
        self._extra = [SIMULATED] if simulated else []
        self.ui = Ui_DevicePanel()
        self.ui.setupUi(self)
        self.session = session
        self.ui.device.addItems(self._extra)
        self.ui.refreshButton.clicked.connect(lambda: self.refresh())
        self.ui.connectButton.clicked.connect(self._toggle)
        session.subscribe(self._update)
        self._update()

    def auto_connect(self, on_finished=lambda: None):
        """Connect to the first Time Tagger found, if any; then on_finished()."""
        self.refresh(then_connect=True, on_finished=on_finished)

    def refresh(self, then_connect=False, on_finished=lambda: None):
        self._set_status("Looking for Time Taggers…")

        def done(serials):
            self._set_serials(serials)
            if not serials:
                self._set_status("No Time Tagger found. Simulated device available."
                                 if self._extra else
                                 "No Time Tagger found. Check the USB cable, then press Refresh.")
            elif then_connect:
                self.connect(on_finished)
                return
            else:
                self._set_status(f"Found: {', '.join(serials)}")
            on_finished()

        def failed(err):
            self._set_serials([])
            self._set_status(f"{err}\nSimulated device available." if self._extra else str(err),
                             warn=True)
            on_finished()

        self.session.scan(done, failed)

    def _set_serials(self, serials):
        combo = self.ui.device
        current = combo.currentText()
        combo.clear()
        combo.addItems([*serials, *self._extra])
        if current in serials:  # else the first one found
            combo.setCurrentText(current)

    def _toggle(self):
        if self.session.connected:
            self.disconnect()
        else:
            self.connect()

    def connect(self, on_finished=lambda: None):
        """on_finished() is called once connected or failed."""
        serial = self.ui.device.currentText()
        self._set_status(f"Connecting to {serial}…")

        def done():
            device = self.session.device
            self._set_status(f"Connected: {device.model} (no hardware)" if serial == SIMULATED
                             else f"Connected: {device.model}, serial {device.serial}")
            on_finished()

        def failed(err):
            self._set_status(f"Could not connect to {serial}: {err}\n"
                             "Check the USB cable, and close other programs using the "
                             "Time Tagger.", warn=True)
            on_finished()

        self.session.open(serial, done, failed)

    def disconnect(self):
        try:
            self.session.close()
        except Exception as err:
            self._set_status(f"Error while disconnecting: {err}", warn=True)
        else:
            self._set_status("Not connected")

    def _set_status(self, text, warn=False):
        set_status(self.ui.status, text, warn)

    def _update(self):
        s, ui = self.session, self.ui
        free = not s.connected and not s.busy
        ui.connectButton.setText("Disconnect" if s.connected else "Connect")
        ui.connectButton.setEnabled(not s.busy and not s.counting and not s.imaging
                                    and ui.device.count() > 0)
        ui.device.setEnabled(free)
        ui.refreshButton.setEnabled(free)
