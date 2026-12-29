"""
Imaging page: lays out the scan, DC, photon and loopback panels, with the plot on
the right. The photon panel uses the Time Tagger connected in Instruments, the DC
and loopback panels the mioDAQ connected in Instruments > Waveform Generator;
without one they are greyed out, and without the NI driver
(session.driver_problem) the device line says so in red.
Layout: app/gui/ui/imaging_page.ui.
"""

from PySide6.QtWidgets import QWidget

from app.gui.imaging.dc_panel import DcPanel
from app.gui.imaging.loopback_panel import LoopbackPanel
from app.gui.imaging.photon_panel import PhotonPanel
from app.gui.imaging.scan_panel import ScanPanel
from app.gui.qtbase import set_status
from app.gui.ui.ui_imaging_page import Ui_ImagingPage
from app.hardware.miodaq import SIMULATED


class ImagingPage(QWidget):
    def __init__(self, session, tagger_session, get_signal, simulated=False, parent=None):
        """
        session : the DeviceSession shared with the Waveform Generator page.
        tagger_session : the TaggerSession shared with the Time Tagger page.
        get_signal : callable -> (waveform (N, 2), ao0_name, ao1_name),
            the signal to send (SignalTab.build_waveform).
        simulated : simulated devices are offered too (debug mode), so one can
            still be connected without the NI driver.
        """
        super().__init__(parent)
        self.ui = Ui_ImagingPage()
        self.ui.setupUi(self)
        self.session = session
        self.simulated = simulated
        plot = self.ui.plot

        self.scan_panel = ScanPanel(session)
        self.dc_panel = DcPanel(session)
        self.photon_panel = PhotonPanel(tagger_session, session)
        self.loopback_panel = LoopbackPanel(session, get_signal, self.photon_panel,
                                            plot.figure, plot.canvas)
        for panel in (self.scan_panel, self.dc_panel, self.photon_panel,
                      self.loopback_panel):
            self.ui.panelsLayout.addWidget(panel)
        self.scan_panel.changed.connect(self.dc_panel.load_scan)
        self.scan_panel.changed.connect(self.loopback_panel.load_scan)

        session.subscribe(self._update)
        self._update()

    def _update(self):
        """Name the device in use: it may be the simulated one."""
        device = self.session.device
        problem = self.session.problem
        driver_problem = None if self.simulated else self.session.driver_problem
        if device is None and driver_problem:
            text, problem = f"not available. {driver_problem}", True
        elif problem:
            text = "stopped working - see Instruments"
        elif device is None:
            text = "not connected - see Instruments"
        elif device.name == SIMULATED:
            text = "simulated (no hardware)"
        else:
            text = device.name
        if device is not None and device.outputting:
            text += " - busy playing waves, see Instruments"
        name = "mioDAQ" if device is not None else "Waveform generator"
        set_status(self.ui.deviceStatus, f"{name}: {text}", warn=bool(problem))

    def shutdown(self):
        """Stop a running test."""
        self.loopback_panel.wait()
