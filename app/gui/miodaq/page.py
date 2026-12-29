"""
Waveform Generator page of the Instruments tab: connect the mioDAQ, which
Imaging uses too, and drive its channels (outputs.py). In debug mode the
analog outputs are set with the signal configuration (SignalTab).
Without the NI driver (session.driver_problem) the page is greyed out, with a red
message at the top saying why; in debug mode only the simulated device
stays usable.
Layout: app/gui/ui/waveform_generator_page.ui.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QLabel, QWidget

from app.gui.miodaq.device_panel import DevicePanel
from app.gui.miodaq.outputs import Outputs
from app.gui.qtbase import set_status
from app.gui.ui.ui_waveform_generator_page import Ui_WaveformGeneratorPage
from app.hardware.miodaq import SIMULATED


class WaveformGeneratorPage(QWidget):
    # Start-up connection ended: available, details. The simulated device does
    # not count as available.
    checked = Signal(bool, str)

    def __init__(self, session, simulated=False, signal_tab=None, parent=None):
        """
        simulated: offer simulated devices too (debug mode).
        signal_tab: a SignalTab to set the analog outputs with (debug mode).
        """
        super().__init__(parent)
        self.ui = ui = Ui_WaveformGeneratorPage()
        ui.setupUi(self)
        self.session = session
        problem = session.driver_problem
        # Without the driver nothing can be connected, except a simulated device
        self.unavailable = bool(problem) and not simulated
        self.problem_label = QLabel()
        self.problem_label.setWordWrap(True)
        self.problem_label.setVisible(bool(problem))
        if problem:
            note = (" Only the simulated device is available." if simulated
                    else "")
            set_status(self.problem_label, f"Not available. {problem}{note}", warn=True)
        ui.pageLayout.insertWidget(0, self.problem_label)

        self.device_panel = DevicePanel(session, simulated=simulated)
        self.device_panel.setMaximumWidth(420)
        ui.panelsLayout.addWidget(self.device_panel)
        if self.unavailable:
            self.device_panel.setEnabled(False)
            self.device_panel._set_status("Not available (see above)")
        self.outputs = Outputs(session, ui, self, signal_tab)
        if signal_tab is not None:  # its plot gets the room left
            ui.outputsRow.setStretch(0, 1)
            ui.outputsRow.setStretch(2, 0)
            ui.pageLayout.setStretchFactor(ui.outputsRow, 1)

    def startup(self):
        """Look for the device and connect to it; then emit `checked`."""
        if self.unavailable:
            self.checked.emit(False, self.session.driver_problem)
        else:
            self.device_panel.auto_connect(self._report)

    def _report(self):
        """Emit `checked` once the start-up connection has ended."""
        device = self.session.device
        self.checked.emit(device is not None and device.name != SIMULATED,
                          self.device_panel.ui.status.text())

    def shutdown(self):
        """Stop the outputs and close the device (analog outputs to 0 V, digital
        lines that were set to LOW)."""
        self.outputs.stop()
        self.device_panel.disconnect_device()
