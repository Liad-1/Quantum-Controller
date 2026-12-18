"""
myDAQ page of the Instruments tab: connect the myDAQ used by Imaging.
"""

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QVBoxLayout, QWidget

from app.gui.mydaq.device_panel import DevicePanel
from app.hardware.mydaq import SIMULATED


class MydaqPage(QWidget):
    checked = Signal(bool, str)  # start-up connection ended: available, details

    def __init__(self, session, auto_connect=True, simulated=False, parent=None):
        """
        auto_connect: connect to a myDAQ once the window is up.
        simulated: offer simulated devices too (debug mode).
        """
        super().__init__(parent)
        self.session = session
        self.device_panel = DevicePanel(session, simulated=simulated)
        self.device_panel.setMaximumWidth(420)
        layout = QVBoxLayout(self)
        layout.addWidget(self.device_panel)
        layout.addStretch(1)

        if auto_connect:
            # Connect once the window is up (opening a myDAQ resets it, ~1 s)
            QTimer.singleShot(200, self._startup)

    def _startup(self):
        self.device_panel.auto_connect()
        device = self.session.device
        self.checked.emit(device is not None and device.name != SIMULATED,
                          self.device_panel.ui.status.text())

    def shutdown(self):
        """Close the device (outputs to 0 V)."""
        self.device_panel.disconnect_device()
