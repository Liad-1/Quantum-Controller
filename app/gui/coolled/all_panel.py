"""
AllPanel: the pE-4000 commands that act on every LED channel at once: turn
the selected ones on / off, and all brighter / dimmer.
Layout: app/gui/ui/coolled_all_panel.ui.
"""

from app.gui.coolled.base import LightPanel
from app.gui.ui.ui_coolled_all_panel import Ui_CoolLEDAllPanel


class AllPanel(LightPanel):
    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_CoolLEDAllPanel()
        ui.setupUi(self)
        ui.allOnButton.clicked.connect(lambda: session.do("all_on"))
        ui.allOffButton.clicked.connect(lambda: session.do("all_off"))
        ui.brighterButton.clicked.connect(lambda: session.do("brighter"))
        ui.dimmerButton.clicked.connect(lambda: session.do("dimmer"))
        self.start()
