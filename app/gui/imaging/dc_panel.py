"""
DcPanel: point the mirror by hand with fixed voltages on ao0 (X) / ao1 (Y).

Each − / + click moves one output by one scan pixel (STEP_SIZE / SCALE from
config.py); holding a button repeats (Qt's auto-repeat). "Go to" jumps to an
X, Y position in micrometres, snapped to the nearest pixel. Both stay inside
the scan grid (get_scan() already guarantees the grid fits the output voltage
limit); a move outside it is refused with a red message (from outside it, − / +
may step towards it). "Zero outputs" returns to 0 V.
Layout: app/gui/ui/dc_panel.ui.
"""

from PySide6.QtWidgets import QGroupBox

from app.config import SCALE, STEP_SIZE
from app.gui.qtbase import show_error
from app.gui.ui.ui_dc_panel import Ui_DcPanel
from app.waveforms.raster import get_scan

AXES = ("X", "Y")
STEP_V = [STEP_SIZE[ch] / SCALE[ch] for ch in range(2)]  # volts per pixel
REPEAT_DELAY_MS = 400     # hold a ± button this long before it repeats
REPEAT_INTERVAL_MS = 60   # then one step every this often
EPS_UM = 1e-9             # tolerance for float rounding at the grid edge


def _range_text(lo, hi):
    return f"{lo:+.2f} to {hi:+.2f} µm"


class DcPanel(QGroupBox):
    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_DcPanel()
        ui.setupUi(self)
        self.session = session
        self.steps = [0, 0]   # position in whole pixels per channel (no float drift)
        _, x_um, y_um, _, _ = get_scan()
        self.bounds_um = [(float(c.min()), float(c.max())) for c in (x_um, y_um)]

        self.value_labels = [ui.ao0Value, ui.ao1Value]
        self.step_buttons = []
        for ch, (minus, plus) in enumerate(((ui.ao0Minus, ui.ao0Plus),
                                            (ui.ao1Minus, ui.ao1Plus))):
            for button, direction in ((minus, -1), (plus, +1)):
                button.setAutoRepeat(True)
                button.setAutoRepeatDelay(REPEAT_DELAY_MS)
                button.setAutoRepeatInterval(REPEAT_INTERVAL_MS)
                button.clicked.connect(
                    lambda _checked=False, b=button, c=ch, d=direction: self._press(b, c, d))
                self.step_buttons.append(button)

        self.targets = [ui.goX, ui.goY]
        for entry in self.targets:
            entry.returnPressed.connect(self.go_to)
        ui.goButton.clicked.connect(self.go_to)
        ui.zeroButton.clicked.connect(self.zero)

        step_text = ", ".join(f"{STEP_V[ch] * 1000:.2f} mV {AXES[ch]}" for ch in range(2))
        range_text = ", ".join(f"{AXES[ch]} {_range_text(*self.bounds_um[ch])}"
                               for ch in range(2))
        ui.help.setText(f"One click = one pixel ({STEP_SIZE[0]:g} µm: {step_text}).\n"
                        f"Hold to repeat. Range: the scan grid,\n{range_text}.")

        session.subscribe(self._update)
        self._update()

    # --- ± buttons -------------------------------------------------------------
    def _press(self, button, ch, direction):
        """One click, or one auto-repeat while held. A failed step releases
        the button so the repeat stops."""
        if not self.session.ready or not self._step(ch, direction):
            button.setDown(False)

    def _stop_repeat(self):
        for button in self.step_buttons:
            if button.isDown():
                button.setDown(False)

    def _step(self, ch, direction):
        """Move one pixel; returns False at the grid edge or on an error.
        From outside the grid (0 V may be, if SCAN_CENTER is not 0), steps
        towards it are allowed."""
        steps = list(self.steps)
        steps[ch] += direction
        outside = self._outside_um(ch, self.steps[ch])
        if not self._in_bounds(ch, steps[ch]) and self._outside_um(ch, steps[ch]) >= outside:
            here = self.steps[ch] * STEP_SIZE[ch]
            where = "outside" if outside > EPS_UM else "at the edge of"
            self._show_error(f"{AXES[ch]} is {where} the scan grid ({here:+.2f} µm). "
                             f"{AXES[ch]} range: {_range_text(*self.bounds_um[ch])}.")
            return False
        return self._move(steps)

    def _outside_um(self, ch, steps):
        """How far outside the scan grid the position is; 0 inside it."""
        lo, hi = self.bounds_um[ch]
        um = steps * STEP_SIZE[ch]
        return max(lo - um, um - hi, 0.0)

    def _in_bounds(self, ch, steps):
        return self._outside_um(ch, steps) <= EPS_UM

    def _show_error(self, text):
        self.ui.errorLabel.setText(text)

    # --- Go to ----------------------------------------------------------------
    def go_to(self):
        if not self.session.ready:
            return
        try:
            target_um = [float(entry.text()) for entry in self.targets]
            steps = [round(um / STEP_SIZE[ch]) for ch, um in enumerate(target_um)]
        except (ValueError, OverflowError):  # round() refuses nan and inf
            self._show_error("X and Y must be numbers in µm, e.g. 1.2 and -0.5.")
            return
        outside = [f"{AXES[ch]} = {target_um[ch]:.2f} µm is outside the scan grid "
                   f"({AXES[ch]}: {_range_text(*self.bounds_um[ch])})."
                   for ch in range(2) if not self._in_bounds(ch, steps[ch])]
        if outside:
            self._show_error("\n".join(outside))
            return
        self._move(steps)

    # --- Output ---------------------------------------------------------------
    def zero(self):
        if not self.session.ready:
            return
        self._move([0, 0])

    def _move(self, steps):
        """Set both outputs to `steps` pixels; returns True on success."""
        if not self.session.ready:
            return False
        v0, v1 = (steps[ch] * STEP_V[ch] for ch in range(2))
        if self._write(lambda: self.session.device.set_dc(v0, v1)):
            self.steps = steps
            self._show_error("")   # a valid move clears the last error
            self.session.notify()  # updates this panel and the grid view
            return True
        return False

    def _write(self, action):
        try:
            action()
            return True
        except ValueError as err:  # outside the AO limit
            self._stop_repeat()
            show_error("Invalid input", err, self)
        except Exception as err:  # hardware error
            self._stop_repeat()
            self.session.check(err)
            show_error("Waveform generator error", err, self)
        self._update()
        return False

    def _update(self):
        s, ui = self.session, self.ui
        # The error label sits outside `inputs`, so it stays red
        ui.inputs.setEnabled(s.ready)
        if not s.ready:
            self._stop_repeat()

        if s.connected and not s.busy:
            # Follow the real outputs: a loopback run or reconnect leaves them at 0 V
            self.steps = [round(v / STEP_V[ch]) for ch, v in enumerate(s.device.last_output)]
        for ch, label in enumerate(self.value_labels):
            v = self.steps[ch] * STEP_V[ch]
            label.setText(f"{v:+.4f} V ({v * SCALE[ch]:+.2f} µm)")

        if s.busy:
            ui.outputStatus.setText("Outputs busy (playing a signal)…")
        elif s.connected:
            v0, v1 = s.device.last_output
            ui.outputStatus.setText(f"Outputs now: ao0 = {v0:+.4f} V, ao1 = {v1:+.4f} V")
        else:
            ui.outputStatus.setText("Connect a waveform generator in Instruments > Waveform Generator.")
