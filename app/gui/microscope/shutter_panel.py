"""
ShutterPanel: UniblitzShutter.write(open=...), the Uniblitz shutter on its
VCM-D1 driver (SHUTTER_PORT). The driver never answers, so "Now" is the last command
sent, not a reading; the driver's front switch must be on REMOTE.
Layout: app/gui/ui/shutter_panel.ui.
"""

from app.gui.microscope.base import NOT_LOADED, ScopePanel
from app.gui.qtbase import set_status
from app.gui.ui.ui_shutter_panel import Ui_ShutterPanel
from app.hardware.microscope import UniblitzShutter

LABEL = UniblitzShutter.label


class ShutterPanel(ScopePanel):
    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_ShutterPanel()
        ui.setupUi(self)
        ui.openButton.clicked.connect(lambda: self.write(LABEL, open=True))
        ui.closeButton.clicked.connect(lambda: self.write(LABEL, open=False))
        self.start()

    def refresh(self):
        s, ui = self.session, self.ui
        if not s.connected:
            set_status(ui.now, "Not connected.")
        elif LABEL in s.failed:
            set_status(ui.now, NOT_LOADED, warn=True)
        else:
            shutter = s.value(LABEL, "Shutter", "Unknown")
            set_status(ui.now, f"Now: {shutter} (last command sent; "
                               "the driver must be on REMOTE)")
