"""
ShutterPanel: one button for the Uniblitz shutter on its VCM-D1 driver
(SHUTTER_PORT), UniblitzShutter.write(open=...). Its hexagon and text show the
shutter: a green outline = open, a filled gray one = closed. A click switches it.

The driver never answers, so this is the last command sent, not a reading; the
driver's front switch must be on REMOTE. Before the first command the state is
not known: the button says so, and a click then closes the shutter.
Layout: app/gui/ui/shutter_panel.ui.
"""

from app.gui.microscope.base import NOT_LOADED, ScopePanel
from app.gui.microscope.mm_widgets._icons import icon
from app.gui.qtbase import set_status
from app.gui.ui.ui_shutter_panel import Ui_ShutterPanel
from app.hardware.microscope import UniblitzShutter

LABEL = UniblitzShutter.label
ICONS = {"Open": "shutter-open", "Closed": "shutter-closed", "Unknown": "device-unknown"}


class ShutterPanel(ScopePanel):
    devices = (LABEL,)

    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_ShutterPanel()
        ui.setupUi(self)
        ui.shutterButton.clicked.connect(self._toggle)
        self.start()

    def _state(self):
        """"Open", "Closed" or "Unknown"."""
        return self.session.value(LABEL, "Shutter", "Unknown")

    def _toggle(self):
        self.write(LABEL, open=self._state() == "Closed")

    def refresh(self):
        s, ui, state = self.session, self.ui, self._state()
        ui.shutterButton.setText(state)
        ui.shutterButton.setIcon(icon(ICONS[state]))
        ui.shutterButton.setToolTip("Click to open the shutter." if state == "Closed"
                                    else "Click to close the shutter.")
        if not s.connected:
            set_status(ui.now, "Not connected.")
        elif LABEL in s.failed:
            set_status(ui.now, NOT_LOADED, warn=True)
        else:
            set_status(ui.now, "Shows the last command sent; the driver must be on REMOTE.")
