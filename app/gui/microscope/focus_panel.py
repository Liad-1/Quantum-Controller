"""
FocusPanel: the focus drives and the Perfect Focus System.

  * Focus        - Focus.write(position=...) to go to a position or jog by a
                   typed amount, Focus.write(step_size_nm=...).
  * PFS offset   - PFSOffset.write(position=...).
  * Perfect Focus - PerfectFocus.write(on=...).

Kept as our own panel (not a pymmcore widget) so every move goes through
Focus.write(), which enforces the FOCUS_Z_RANGE safety limit.
Layout: app/gui/ui/focus_panel.ui.
"""

from app.gui.microscope.base import NOT_LOADED, ScopePanel, range_text, set_choices
from app.gui.qtbase import set_status
from app.gui.ui.ui_focus_panel import Ui_FocusPanel

FOCUS, PFS_OFFSET, PFS = "Focus", "PFS-Offset", "PerfectFocus"
STEP_PROP = "FocusStepSize_(nm)"


class FocusPanel(ScopePanel):
    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_FocusPanel()
        ui.setupUi(self)

        ui.target.returnPressed.connect(self._go_to)
        ui.moveButton.clicked.connect(self._go_to)
        ui.jogMinus.clicked.connect(lambda: self._jog(-1))
        ui.jogPlus.clicked.connect(lambda: self._jog(+1))
        ui.stepSet.clicked.connect(self._set_step)
        ui.offset.returnPressed.connect(self._set_offset)
        ui.offsetMove.clicked.connect(self._set_offset)
        ui.pfsOn.clicked.connect(lambda: self.write(PFS, on=True))
        ui.pfsOff.clicked.connect(lambda: self.write(PFS, on=False))
        self.start()

    def _go_to(self):
        position = self.number(self.ui.target.text(), "Focus position")
        if position is not None:
            self.write(FOCUS, position=position)

    def _jog(self, direction):
        amount = self.number(self.ui.jog.text(), "Jog amount")
        if amount is None:
            return
        current = self.session.value(FOCUS, "Position_um", None)
        if current is None:
            return
        self.write(FOCUS, position=float(current) + direction * amount)

    def _set_step(self):
        step = self.number(self.ui.step.currentText(), "Step size", kind=int)
        if step is not None:
            self.write(FOCUS, step_size_nm=step)

    def _set_offset(self):
        position = self.number(self.ui.offset.text(), "PFS offset")
        if position is not None:
            self.write(PFS_OFFSET, position=position)

    def refresh(self):
        s, ui = self.session, self.ui
        if not s.connected:
            for label in (ui.focusNow, ui.offsetNow, ui.pfsNow):
                set_status(label, "")
            return
        self._refresh_focus(s)
        self._refresh_offset(s)
        if PFS in s.failed:
            set_status(ui.pfsNow, NOT_LOADED, warn=True)
        else:
            set_status(ui.pfsNow, f"Now: {s.value(PFS, 'State') or '?'}")

    def _refresh_focus(self, s):
        ui = self.ui
        if FOCUS in s.failed:
            set_status(ui.focusNow, NOT_LOADED, warn=True)
            return
        position = s.value(FOCUS, "Position_um", None)
        step = s.value(FOCUS, STEP_PROP)
        set_choices(ui.step, s.allowed(FOCUS, STEP_PROP), step)
        if not ui.target.text() and position is not None:
            ui.target.setText(f"{position:g}")
        position_text = "?" if position is None else f"{position:.3f} µm"
        set_status(ui.focusNow,
                   f"Now: {position_text}, step size {step} nm. "
                   f"Range: {range_text(*s.limits(FOCUS, 'Position_um'), ' µm')}")

    def _refresh_offset(self, s):
        ui = self.ui
        if PFS_OFFSET in s.failed:
            set_status(ui.offsetNow, NOT_LOADED, warn=True)
            return
        offset = s.value(PFS_OFFSET, "Position_um", None)
        if not ui.offset.text() and offset is not None:
            ui.offset.setText(f"{offset:g}")
        offset_text = "?" if offset is None else f"{offset:.3f}"
        set_status(ui.offsetNow,
                   f"Now: {offset_text}. "
                   f"Range: {range_text(*s.limits(PFS_OFFSET, 'Position_um'))}")
