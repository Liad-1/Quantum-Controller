"""
MirrorPanel: one flipper mirror. Its button shows the position with the
shutter's hexagon (gray at 0, green at 1) and flips the mirror when clicked.
Layout: app/gui/ui/flipper_mirror_panel.ui.
"""

from PySide6.QtWidgets import QGroupBox

from app.gui.microscope.mm_widgets._icons import icon
from app.gui.qtbase import set_status
from app.gui.ui.ui_flipper_mirror_panel import Ui_FlipperMirrorPanel


class MirrorPanel(QGroupBox):
    def __init__(self, session, serial, parent=None):
        super().__init__(parent)
        self.ui = Ui_FlipperMirrorPanel()
        self.ui.setupUi(self)
        self.session = session
        self.serial = serial
        self.state = None  # its MirrorState
        self.ui.flipButton.clicked.connect(self._flip)

    def show_state(self, state, enabled=True):
        self.state = state
        ui, at_1 = self.ui, state.position == 1
        self.setTitle(f"Flipper mirror {self.serial}" + (f" ({state.model})" if state.model else ""))
        ui.flipButton.setIcon(icon("shutter-open" if at_1 else "shutter-closed"))
        ui.flipButton.setEnabled(enabled and state.connected and not state.moving)
        if not state.connected:
            ui.flipButton.setText("Not connected")
        elif state.moving:
            ui.flipButton.setText("Moving…")
        elif state.position is None:
            ui.flipButton.setText("Between positions")
        else:
            ui.flipButton.setText(f"Position {state.position}")
        set_status(ui.now, state.problem, warn=True)

    def _flip(self):
        self.ui.flipButton.setEnabled(False)  # until the mirror has been read again
        self.session.move(self.serial, 0 if self.state.position == 1 else 1)
