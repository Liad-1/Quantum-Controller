"""
Waveform Generator page of the Instruments tab: choose the kind of generator
(myDAQ or mioDAQ; kinds with no device found are greyed out), connect the
device that Imaging uses too, and drive its channels (outputs.py). In debug
mode the analog outputs are set with the signal configuration (SignalTab).
Without the NI driver (daq_problem) the page is greyed out, with a red
message under the generator choice saying why; in debug mode only the
simulated device stays usable.
Layout: app/gui/ui/waveform_generator_page.ui.
"""

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QLabel, QWidget

from app.gui.mydaq.device_panel import DevicePanel
from app.gui.mydaq.outputs import Outputs
from app.gui.qtbase import set_status
from app.gui.ui.ui_waveform_generator_page import Ui_WaveformGeneratorPage
from app.hardware.mydaq import KINDS, SIMULATED


class WaveformGeneratorPage(QWidget):
    # Start-up connection ended: emitted once for each kind (myDAQ, mioDAQ)
    # with kind, available, details. Only the kind connected is available.
    checked = Signal(str, bool, str)

    def __init__(self, session, auto_connect=True, simulated=False, signal_tab=None,
                 daq_problem=None, parent=None):
        """
        auto_connect: connect to a device once the window is up.
        simulated: offer simulated devices too (debug mode).
        signal_tab: a SignalTab to set the analog outputs with (debug mode).
        daq_problem: why real devices can't be used (mydaq.driver_problem()),
            or None if they can.
        """
        super().__init__(parent)
        self.ui = ui = Ui_WaveformGeneratorPage()
        ui.setupUi(self)
        self.session = session
        ui.generator.addItems(KINDS)
        self.daq_problem = daq_problem
        # Without the driver nothing can be connected, except a simulated device
        self.unavailable = bool(daq_problem) and not simulated
        self.problem_label = QLabel()
        self.problem_label.setWordWrap(True)
        self.problem_label.setVisible(bool(daq_problem))
        if daq_problem:
            note = (" Only the simulated device is available." if simulated
                    else "")
            set_status(self.problem_label, f"Not available. {daq_problem}{note}", warn=True)
        ui.pageLayout.insertWidget(1, self.problem_label)  # under the generator choice

        self.device_panel = DevicePanel(session, simulated=simulated, kind=KINDS[0])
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

        ui.generator.activated.connect(
            lambda _index: self.device_panel.set_kind(ui.generator.currentText()))
        self.device_panel.found.connect(self._show_available)
        self.device_panel.kind_chosen.connect(ui.generator.setCurrentText)
        session.subscribe(self._update)
        self._show_available()
        self._update()

        if auto_connect:
            # Connect once the window is up (opening a device resets it, ~1 s)
            QTimer.singleShot(200, self._startup)

    def _show_available(self):
        """Grey out the kinds with no device found; if the chosen one is one of
        them, choose the first available instead (unless connected)."""
        combo, available = self.ui.generator, self.device_panel.available_kinds()
        for i, kind in enumerate(KINDS):
            combo.model().item(i).setEnabled(kind in available)
        if (combo.currentText() not in available and available
                and not self.session.connected):
            combo.setCurrentText(next(kind for kind in KINDS if kind in available))
            self.device_panel.set_kind(combo.currentText())

    def _update(self):
        self.ui.generator.setEnabled(not self.unavailable and not self.session.connected
                                     and not self.session.busy)

    def _startup(self):
        if self.unavailable:
            for kind in KINDS:
                self.checked.emit(kind, False, self.daq_problem)
            return
        self.device_panel.auto_connect(self._report)

    def _report(self):
        """Emit `checked` for each kind, once the start-up connection has ended."""
        device = self.session.device
        connected = device.kind if device is not None and device.name != SIMULATED else None
        status = self.device_panel.ui.status.text()
        for kind in KINDS:
            if connected is None or kind == connected:
                self.checked.emit(kind, kind == connected, status)
            else:
                self.checked.emit(kind, False, f"Not connected: the app uses the {connected}")

    def shutdown(self):
        """Stop the outputs and close the device (analog outputs to 0 V, digital
        lines that were set to LOW)."""
        self.outputs.stop()
        self.device_panel.disconnect_device()
