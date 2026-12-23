"""
OutputsPanel: the pE-4000's rear outputs E-H, each a TTL line and a 0-10 V
analogue voltage for other equipment. The unit can't report them, so the
panel shows what the app last set (all low and 0 V on connect).
Layout: app/gui/ui/coolled_outputs_panel.ui.
"""

from functools import partial

from app.gui.coolled.base import LightPanel, set_quietly
from app.gui.ui.ui_coolled_outputs_panel import Ui_CoolLEDOutputsPanel
from app.hardware.coolled import OUTPUTS


class OutputsPanel(LightPanel):
    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_CoolLEDOutputsPanel()
        ui.setupUi(self)
        for ch in OUTPUTS:
            getattr(ui, f"ttl{ch}").clicked.connect(partial(self._set, ch))
            getattr(ui, f"volts{ch}").valueChanged.connect(partial(self._set, ch))
        self.start()

    def _set(self, ch, _value=None):
        high = getattr(self.ui, f"ttl{ch}").isChecked()
        level = round(getattr(self.ui, f"volts{ch}").value() * 10)  # 10 V = 100%
        self.session.do("set_outputs", {ch: (high, level)})

    def refresh(self, unit):
        for ch, out in unit.outputs.items():
            set_quietly(getattr(self.ui, f"ttl{ch}"), out.on)
            set_quietly(getattr(self.ui, f"volts{ch}"), out.level / 10)
