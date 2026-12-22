"""
Imaging page: lays out the DC and loopback panels, with the plot on the
right. They use the myDAQ or mioDAQ connected in Instruments > Waveform Generator.
Layout: app/gui/ui/imaging_page.ui.
"""

from PySide6.QtWidgets import QWidget

from app.gui.imaging.dc_panel import DcPanel
from app.gui.imaging.loopback_panel import LoopbackPanel
from app.gui.qtbase import set_status
from app.gui.ui.ui_imaging_page import Ui_ImagingPage
from app.hardware.mydaq import SIMULATED


class ImagingPage(QWidget):
    def __init__(self, session, get_signal, clock_rate, parent=None):
        """
        session : the DeviceSession shared with the Waveform Generator page.
        get_signal : callable -> (waveform (N, 2), ao0_name, ao1_name),
            the signal to send (SignalTab.build_waveform).
        clock_rate : AO sample rate of that signal.
        """
        super().__init__(parent)
        self.ui = Ui_ImagingPage()
        self.ui.setupUi(self)
        self.session = session
        plot = self.ui.plot

        self.dc_panel = DcPanel(session)
        self.loopback_panel = LoopbackPanel(session, get_signal, clock_rate,
                                            plot.figure, plot.canvas)
        for panel in (self.dc_panel, self.loopback_panel):
            self.ui.panelsLayout.addWidget(panel)

        session.subscribe(self._update)
        self._update()

    def _update(self):
        """Name the device in use: it may be the simulated one."""
        device = self.session.device
        problem = self.session.problem
        if problem:
            text = "stopped working - see Instruments"
        elif device is None:
            text = "not connected - see Instruments"
        elif device.name == SIMULATED:
            text = "simulated (no hardware)"
        else:
            text = device.name
        if device is not None and device.outputting:
            text += " - busy playing waves, see Instruments"
        kind = device.kind if device is not None else "Waveform generator"
        set_status(self.ui.deviceStatus, f"{kind}: {text}", warn=bool(problem))

    def shutdown(self):
        """Stop a running test."""
        self.loopback_panel.wait()
