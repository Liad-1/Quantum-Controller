"""
UnitPanel: the pE-4000 as a whole: lock its Control Pod, read its state now,
and its firmware versions.
Layout: app/gui/ui/coolled_unit_panel.ui.
"""

from app.gui.coolled.base import LightPanel, set_quietly
from app.gui.ui.ui_coolled_unit_panel import Ui_CoolLEDUnitPanel


class UnitPanel(LightPanel):
    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_CoolLEDUnitPanel()
        ui.setupUi(self)
        ui.lockPod.clicked.connect(lambda checked: session.do("lock_pod", checked))
        ui.readButton.clicked.connect(session.read)
        self.start()

    def refresh(self, unit):
        set_quietly(self.ui.lockPod, unit.pod_locked)
        v = unit.versions
        pod = v.get("XPOD_FW", "?")
        pod_text = "Control Pod not detected" if pod == "0.0.0" else f"Control Pod firmware {pod}"
        self.ui.info.setText(f"{unit.model}, firmware {v.get('XFW_VER', '?')}, "
                             f"hardware {v.get('XHW_VER', '?')}; {pod_text}")
