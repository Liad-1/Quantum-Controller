"""
Time Tagger page of the Instruments tab: lays out the panels around one
shared TaggerSession, with the live count rate on the right.
Layout: app/gui/ui/timetagger_page.ui.
"""

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QWidget

from app.gui.timetagger.connect_panel import ConnectPanel
from app.gui.timetagger.counts_panel import CountsPanel
from app.gui.timetagger.session import TaggerSession
from app.gui.timetagger.settings_panel import SettingsPanel
from app.gui.ui.ui_timetagger_page import Ui_TimeTaggerPage


class TimeTaggerPage(QWidget):
    checked = Signal(bool, str)  # start-up connection ended: available, details

    def __init__(self, auto_connect=True, simulated=False, parent=None):
        """
        auto_connect: connect to a Time Tagger, if found, once the window is up.
        simulated: offer a simulated Time Tagger too (debug mode).
        """
        super().__init__(parent)
        self.ui = ui = Ui_TimeTaggerPage()
        ui.setupUi(self)
        self.session = TaggerSession(self)

        self.connect_panel = ConnectPanel(self.session, simulated=simulated)
        self.settings_panel = SettingsPanel(self.session)
        self.counts_panel = CountsPanel(self.session, self.settings_panel.channel,
                                        ui.plot.figure, ui.plot.canvas)
        for panel in (self.connect_panel, self.settings_panel, self.counts_panel):
            ui.panelsLayout.addWidget(panel)

        if auto_connect:
            QTimer.singleShot(200, self._startup)

    def _startup(self):
        # Never connects to the simulated tagger, so connected = a real one
        self.connect_panel.auto_connect(lambda: self.checked.emit(
            self.session.connected, self.connect_panel.ui.status.text()))

    def shutdown(self):
        """Let a running scan or connect finish, then free the tagger."""
        self.session.shutdown()
