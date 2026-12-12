"""
Output Test tab: lays out the device, DC and loopback panels around one
shared DeviceSession, with the plot on the right.
Layout: app/gui/ui/output_test_tab.ui.
"""

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QWidget

from app.gui.output_test.dc_panel import DcPanel
from app.gui.output_test.device_panel import DevicePanel
from app.gui.output_test.loopback_panel import LoopbackPanel
from app.gui.output_test.session import DeviceSession
from app.gui.ui.ui_output_test_tab import Ui_OutputTestTab


class OutputTestTab(QWidget):
    def __init__(self, get_signal, clock_rate, auto_connect=True, parent=None):
        """
        get_signal : callable -> (waveform (N, 2), ao0_name, ao1_name),
            the signal configured in the Signal Configuration tab.
        clock_rate : AO sample rate of that signal.
        auto_connect : connect to a myDAQ once the window is up.
        """
        super().__init__(parent)
        self.ui = Ui_OutputTestTab()
        self.ui.setupUi(self)
        self.session = DeviceSession(self)
        plot = self.ui.plot

        self.device_panel = DevicePanel(self.session)
        self.dc_panel = DcPanel(self.session)
        self.loopback_panel = LoopbackPanel(self.session, get_signal, clock_rate,
                                            plot.figure, plot.canvas)
        for panel in (self.device_panel, self.dc_panel, self.loopback_panel):
            self.ui.panelsLayout.addWidget(panel)

        if auto_connect:
            # Connect once the window is up (opening a myDAQ resets it, ~1 s)
            QTimer.singleShot(200, self.device_panel.auto_connect)

    def shutdown(self):
        """Let a running test finish, then close the device (outputs to 0 V)."""
        self.loopback_panel.wait()
        self.device_panel.disconnect()
