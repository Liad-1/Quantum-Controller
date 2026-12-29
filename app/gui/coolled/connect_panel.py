"""
ConnectPanel: find the pE-4000's COM ports (in debug mode also offer a
simulated unit) and connect.
Layout: app/gui/ui/device_panel.ui (the same as the mioDAQ's).
"""

from PySide6.QtWidgets import QGroupBox

from app.gui.qtbase import set_status
from app.gui.ui.ui_device_panel import Ui_DevicePanel
from app.hardware.coolled import SIMULATED

NOT_FOUND = ("No pE-4000 found. Check that it is switched on and plugged into a "
             "motherboard USB port, and that CoolLED's USB driver is installed; "
             "then press Refresh.")


class ConnectPanel(QGroupBox):
    def __init__(self, session, simulated=False, parent=None):
        """simulated: offer a simulated pE-4000 too (debug mode)."""
        super().__init__(parent)
        self._extra = [SIMULATED] if simulated else []
        self.ui = Ui_DevicePanel()
        self.ui.setupUi(self)
        self.setTitle("CoolLED pE-4000")
        self.session = session
        self.ui.device.addItems(self._extra)
        self.ui.device.setToolTip("The pE-4000's COM port (it has two; either works).")
        self.ui.refreshButton.setToolTip("Look for plugged-in pE-4000s again.")
        self.ui.refreshButton.clicked.connect(lambda: self.refresh())
        self.ui.connectButton.clicked.connect(self._toggle)
        session.subscribe(self._update)
        self._update()

    def auto_connect(self, on_finished=lambda: None):
        """Connect to the first pE-4000 found, if any; then on_finished()."""
        if self.refresh():
            self.connect(on_finished)
        else:
            on_finished()

    def refresh(self):
        """List the pE-4000 ports; returns True if one was found."""
        try:
            ports = self.session.ports()
        except Exception as err:
            ports = []
            self._set_status(f"Could not look for the pE-4000: {err}", warn=True)
        else:
            if ports:
                self._set_status(f"Found on {', '.join(ports)}")
            else:
                self._set_status(NOT_FOUND + ("\nSimulated unit available." if self._extra else ""),
                                 warn=not self._extra)
        combo = self.ui.device
        current = combo.currentText()
        combo.clear()
        combo.addItems([*ports, *self._extra])
        if current in ports:
            combo.setCurrentText(current)
        return bool(ports)

    def _toggle(self):
        if self.session.connected:
            self.disconnect()
        else:
            self.connect()

    def connect(self, on_finished=lambda: None):
        port = self.ui.device.currentText()
        self._set_status(f"Connecting to {port}…")

        def done():
            unit = self.session.unit
            fw = unit.versions.get("XFW_VER", "?")
            self._set_status(f"Connected: {unit.model} (no hardware)" if port == SIMULATED
                             else f"Connected: {unit.model} on {port}, firmware {fw}", ok=True)
            on_finished()

        def failed(err):
            self._set_status(f"Could not connect on {port}: {err}\n"
                             "Check that the pE-4000 is on and no other program uses it.",
                             warn=True)
            on_finished()

        self.session.open(port, done, failed)

    def disconnect(self):
        try:
            self.session.close()
        except Exception as err:
            self._set_status(f"Error while disconnecting: {err}", warn=True)
        else:
            self._set_status("Not connected (the LEDs stay as they are)")

    def _set_status(self, text, warn=False, ok=False):
        set_status(self.ui.status, text, warn, ok)

    def _update(self):
        s, ui = self.session, self.ui
        free = not s.connected and not s.connecting
        ui.connectButton.setText("Disconnect" if s.connected else "Connect")
        ui.connectButton.setEnabled(not s.connecting and ui.device.count() > 0)
        ui.device.setEnabled(free)
        ui.refreshButton.setEnabled(free)
