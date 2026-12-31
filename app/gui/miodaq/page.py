"""
Waveform Generator page of the Instruments tab: connect the mioDAQ, which
Imaging uses too, and drive its channels (outputs.py).
Without the NI driver (session.driver_problem) the page is greyed out, with a red
message at the top saying why.
Layout: app/gui/ui/waveform_generator_page.ui.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QLabel, QWidget

from app.gui.miodaq.device_panel import DevicePanel
from app.gui.miodaq.outputs import Outputs
from app.gui.qtbase import set_status
from app.gui.ui.ui_waveform_generator_page import Ui_WaveformGeneratorPage


class WaveformGeneratorPage(QWidget):
    checked = Signal(bool, str)  # start-up connection ended: available, details

    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_WaveformGeneratorPage()
        ui.setupUi(self)
        self.session = session
        problem = session.driver_problem
        self.unavailable = bool(problem)  # without the driver nothing can be connected
        self.problem_label = QLabel()
        self.problem_label.setWordWrap(True)
        self.problem_label.setVisible(self.unavailable)
        if self.unavailable:
            set_status(self.problem_label, f"Not available. {problem}", warn=True)
        ui.pageLayout.insertWidget(0, self.problem_label)

        self.device_panel = DevicePanel(session)
        self.device_panel.setMaximumWidth(420)
        ui.panelsLayout.addWidget(self.device_panel)
        if self.unavailable:
            self.device_panel.setEnabled(False)
            self.device_panel._set_status("Not available (see above)")
        self.outputs = Outputs(session, ui, self)

    def startup(self):
        """Look for the device and connect to it; then emit `checked`."""
        if self.unavailable:
            self.checked.emit(False, self.session.driver_problem)
        else:
            self.device_panel.auto_connect(self._report)

    def _report(self):
        """Emit `checked` once the start-up connection has ended."""
        self.checked.emit(self.session.connected, self.device_panel.ui.status.text())

    def shutdown(self):
        """Stop the outputs and close the device (analog outputs to 0 V, digital
        lines that were set to LOW)."""
        self.outputs.stop()
        self.device_panel.disconnect_device()
