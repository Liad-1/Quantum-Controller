"""
DevicePanel: pick a myDAQ (in debug mode also a simulated one) and connect / disconnect.
Layout: app/gui/ui/device_panel.ui.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QGroupBox

from app.config import MYDAQ_DEVICE
from app.gui.qtbase import set_status
from app.gui.ui.ui_device_panel import Ui_DevicePanel
from app.hardware.mydaq import SIMULATED, list_devices


class DevicePanel(QGroupBox):
    def __init__(self, session, simulated=False, parent=None):
        """simulated: offer simulated devices too (debug mode)."""
        super().__init__(parent)
        self.simulated = simulated
        self.ui = Ui_DevicePanel()
        self.ui.setupUi(self)
        self.session = session

        self.ui.refreshButton.clicked.connect(self.refresh)
        self.ui.connectButton.clicked.connect(self._toggle)

        session.subscribe(self._update)
        session.lost.connect(self._on_lost)
        self.refresh()

    def device_names(self):
        combo = self.ui.device
        return [combo.itemText(i) for i in range(combo.count())]

    def refresh(self):
        names = list_devices(simulated=self.simulated)
        combo = self.ui.device
        current = combo.currentText()
        combo.clear()
        combo.addItems(names)
        if current in names:
            combo.setCurrentText(current)
        elif MYDAQ_DEVICE in names:
            combo.setCurrentText(MYDAQ_DEVICE)
        if not self.session.connected:
            if not names:
                self._set_status("No myDAQ found. Check the USB cable and that NI-DAQmx is "
                                 "installed, then press Refresh.", warn=True)
            elif names == [SIMULATED]:
                self._set_status("No myDAQ found (or NI-DAQmx not installed). "
                                 "Simulated device available.")
            else:
                self._set_status("Not connected")
        self._update()

    def auto_connect(self):
        """Connect to the first myDAQ that opens; otherwise, in debug mode, to
        the simulated one."""
        self.refresh()
        failed = []
        for name in self.device_names():
            if name == SIMULATED:
                continue
            self.ui.device.setCurrentText(name)
            if self.connect():
                self._set_status(f"Connected: {name} (found automatically)")
                return
            failed.append(name)
        problem = (f"Could not open {', '.join(failed)} (in use by NI MAX / "
                   "LabVIEW, or unplugged?)")
        if not self.simulated:
            if failed:  # else refresh() has said that there is none
                self._set_status(f"{problem}. Press Connect to retry.", warn=True)
            return
        self.ui.device.setCurrentText(SIMULATED)
        self.connect()
        if failed:
            self._set_status(f"{problem} - using the simulated device. "
                             "Press Disconnect, then Connect to retry.", warn=True)
        else:
            self._set_status("No myDAQ found - connected to the simulated device.")

    def _toggle(self):
        if self.session.connected:
            self.disconnect()
        else:
            self.connect()

    def connect(self):
        """Connect to the selected device; returns True on success."""
        name = self.ui.device.currentText()
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        QApplication.processEvents()  # show the cursor before the ~1 s reset
        try:
            self.session.open(name)
        except Exception as err:
            self._set_status(f"Could not connect to {name}: {err}\n"
                             "Check the USB cable, and close NI MAX test panels, "
                             "LabVIEW or other scripts using the myDAQ.", warn=True)
            return False
        else:
            kind = " (no hardware)" if name == SIMULATED else ""
            self._set_status(f"Connected: {name}{kind}")
            return True
        finally:
            QApplication.restoreOverrideCursor()

    def disconnect(self):
        name = self.session.device.name if self.session.connected else ""
        try:
            self.session.close()
        except Exception as err:
            self._set_status(f"Error while closing {name}: {err}", warn=True)
        else:
            self._set_status("Not connected")

    def _on_lost(self, problem):
        self._set_status(f"The myDAQ stopped working and was disconnected: {problem}\n"
                         "Check the USB cable, then press Connect.", warn=True)

    def _set_status(self, text, warn=False):
        set_status(self.ui.status, text, warn)

    def _update(self):
        s, ui = self.session, self.ui
        ui.connectButton.setText("Disconnect" if s.connected else "Connect")
        ui.connectButton.setEnabled(not s.busy and ui.device.count() > 0)
        ui.device.setEnabled(not s.connected)
        ui.refreshButton.setEnabled(not s.connected)
