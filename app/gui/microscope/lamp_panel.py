"""
LampPanel: Lamp.write(on=..., voltage=..., control=...).
Kept as our own panel (not a pymmcore widget) so every change goes through
Lamp.write(), which refuses voltages outside the lamp's limits.
Layout: app/gui/ui/lamp_panel.ui.
"""

from app.gui.microscope.base import NOT_LOADED, ScopePanel, range_text, set_choices
from app.gui.qtbase import set_status
from app.gui.ui.ui_lamp_panel import Ui_LampPanel
from app.hardware.microscope import LAMP_VOLTAGE_RANGE

LABEL = "Lamp"


class LampPanel(ScopePanel):
    devices = (LABEL,)

    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_LampPanel()
        ui.setupUi(self)

        ui.onButton.clicked.connect(lambda: self.write(LABEL, on=True))
        ui.offButton.clicked.connect(lambda: self.write(LABEL, on=False))
        ui.voltage.returnPressed.connect(self._set_voltage)
        ui.voltageSet.clicked.connect(self._set_voltage)
        ui.controlSet.clicked.connect(
            lambda: self.write(LABEL, control=ui.control.currentText()))
        self.start()

    def _limits(self):
        lo, hi = self.session.limits(LABEL, "Voltage")
        return (lo, hi) if (lo, hi) != (None, None) else LAMP_VOLTAGE_RANGE

    def _set_voltage(self):
        volts = self.number(self.ui.voltage.text(), "Voltage")
        if volts is not None:
            self.write(LABEL, voltage=volts)

    def refresh(self):
        s, ui = self.session, self.ui
        if not s.connected:
            set_status(ui.now, "Not connected.")
            return
        if LABEL in s.failed:
            set_status(ui.now, NOT_LOADED, warn=True)
            return
        voltage, control = s.value(LABEL, "Voltage"), s.value(LABEL, "Control")
        set_choices(ui.control, s.allowed(LABEL, "Control"), control)
        ui.voltageRange.setText(f"V ({range_text(*self._limits())})")
        if not ui.voltage.text():
            ui.voltage.setText(str(voltage))
        on = {"1": "On", "0": "Off"}.get(s.value(LABEL, "OnOff"), s.value(LABEL, "OnOff"))
        set_status(ui.now, f"Now: {on}, {voltage} V, control: {control}")
