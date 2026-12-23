"""
CoolLED pE-4000 page of Instruments > Light Source: the connection, unit and
all-channel panels on the left, one panel per LED channel A-D on the right,
around one shared LightSession.
Layout: app/gui/ui/coolled_page.ui.
"""

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QWidget

from app.gui.coolled.all_panel import AllPanel
from app.gui.coolled.channel_panel import ChannelPanel
from app.gui.coolled.connect_panel import ConnectPanel
from app.gui.coolled.outputs_panel import OutputsPanel
from app.gui.coolled.session import LightSession
from app.gui.coolled.unit_panel import UnitPanel
from app.gui.ui.ui_coolled_page import Ui_CoolLEDPage
from app.hardware.coolled import LEDS


class CoolLEDPage(QWidget):
    checked = Signal(bool, str)  # start-up connection ended: available, details

    def __init__(self, auto_connect=True, simulated=False, parent=None):
        """
        auto_connect: connect to a pE-4000, if found, once the window is up.
        simulated: offer a simulated pE-4000 too (debug mode).
        """
        super().__init__(parent)
        self.ui = ui = Ui_CoolLEDPage()
        ui.setupUi(self)
        self.session = LightSession(self)

        self.connect_panel = ConnectPanel(self.session, simulated=simulated)
        self.unit_panel = UnitPanel(self.session)
        self.all_panel = AllPanel(self.session)
        self.outputs_panel = OutputsPanel(self.session)
        for panel in (self.connect_panel, self.unit_panel, self.all_panel, self.outputs_panel):
            ui.leftLayout.addWidget(panel)
        self.channel_panels = {ch: ChannelPanel(self.session, ch) for ch in LEDS}
        for i, panel in enumerate(self.channel_panels.values()):
            ui.channelsGrid.addWidget(panel, i // 2, i % 2)

        if auto_connect:
            QTimer.singleShot(200, self._startup)

    def _startup(self):
        # Never connects to the simulated unit, so connected = a real one
        self.connect_panel.auto_connect(lambda: self.checked.emit(
            self.session.connected, self.connect_panel.ui.status.text()))

    def shutdown(self):
        """Turn every LED and output off and free the port."""
        self.session.shutdown()
