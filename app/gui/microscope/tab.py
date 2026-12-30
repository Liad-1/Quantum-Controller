"""
Microscope page of the Instruments tab: lays out the connection and write panels around one shared
ScopeSession, with the property list (read side) on the right.
Layout: app/gui/ui/microscope_tab.ui.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from app.gui.microscope.connect_panel import ConnectPanel
from app.gui.microscope.device_widgets_panel import turrets_panel
from app.gui.microscope.focus_panel import FocusPanel
from app.gui.microscope.lamp_panel import LampPanel
from app.gui.microscope.properties_panel import PropertiesPanel
from app.gui.microscope.session import ScopeSession
from app.gui.microscope.shutter_panel import ShutterPanel
from app.gui.ui.ui_microscope_tab import Ui_MicroscopeTab
from app.hardware.microscope import SerialPort, TE2000Hub


class MicroscopeTab(QWidget):
    checked = Signal(bool, str)  # start-up connection ended: available, details

    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_MicroscopeTab()
        ui.setupUi(self)
        self.session = ScopeSession(self)

        self.connect_panel = ConnectPanel(self.session)
        # Insert above each column's spacer, so the panels sit at the top
        for layout, panels in (
                (ui.leftLayout, (self.connect_panel, LampPanel(self.session),
                                 ShutterPanel(self.session))),
                (ui.rightLayout, (turrets_panel(self.session), FocusPanel(self.session)))):
            for i, panel in enumerate(panels):
                layout.insertWidget(i, panel)
        ui.readLayout.addWidget(PropertiesPanel(self.session))

    def startup(self, port=None):
        """Connect to the microscope on `port` (None = look for it, "" = it was not
        found: load only the shutter); then emit `checked`."""
        def finished():
            # Micro-Manager connects even with the microscope switched off; then
            # its hub, which every other instrument goes through, fails to load
            s = self.session
            self.checked.emit(s.connected and TE2000Hub.label not in s.failed,
                              s.failed.get(SerialPort.label)
                              or self.connect_panel.ui.status.text())

        self.connect_panel.connect(finished, port)

    def shutdown(self):
        """Let a running call finish, close the shutter, turn the lamp off, then
        unload the devices (frees the COM ports)."""
        self.session.shutdown()
