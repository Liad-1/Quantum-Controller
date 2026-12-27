"""
DcPanel: point the mirror by hand with fixed voltages on X and Y.

X and Y are the scan axes, not channels: scan_axes.py puts them on the
waveform generator's outputs (X on ao0 and Y on ao1 by default), and each
label shows the channel in use, e.g. "X (ao0)". An axis the generator has no
channel for is greyed out (and kept at 0 V); with neither, the whole panel is.

Each − / + click moves one output by one scan pixel (STEP_SIZE / SCALE from
config.py; load_scan() follows a new scan); holding a button repeats (Qt's
auto-repeat). "Go to" jumps to an X, Y position in micrometres, snapped to the nearest pixel. Both stay inside
the scan grid; a move outside it is refused with a red message (from outside it, − / +
may step towards it), and so is one above the output voltage limit, which a
large scan grid may pass. "Zero outputs" returns to 0 V.
Layout: app/gui/ui/dc_panel.ui.
"""

from PySide6.QtWidgets import QGroupBox

from app import config
from app.config import SCALE
from app.gui.qtbase import show_error
from app.gui.ui.ui_dc_panel import Ui_DcPanel
from app.hardware.scan_axes import AXES, axis_channels, from_outputs, label, to_outputs
from app.waveforms.raster import get_scan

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
        self.steps = [0, 0]   # position in whole pixels per axis, X and Y (no float drift)
        self.axes = None      # {axis: channel or None} of the connected device

        self.axis_labels = [ui.xLabel, ui.yLabel]
        self.value_labels = [ui.xValue, ui.yValue]
        # Greyed out together when the axis has no channel
        self.axis_widgets = [(ui.xLabel, ui.xMinus, ui.xValue, ui.xPlus, ui.goX),
                             (ui.yLabel, ui.yMinus, ui.yValue, ui.yPlus, ui.goY)]
        self.step_buttons = []
        for ch, (minus, plus) in enumerate(((ui.xMinus, ui.xPlus),
                                            (ui.yMinus, ui.yPlus))):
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

        session.subscribe(self._update)
        self.load_scan()

    def load_scan(self):
        """Take the steps and the range from the scan in config.py. The outputs
        stay where they are, shown to the nearest new pixel."""
        _, x_um, y_um, _, _ = get_scan()
        self.bounds_um = [(float(c.min()), float(c.max())) for c in (x_um, y_um)]
        self.step_um = list(config.STEP_SIZE)
        self.step_v = [self.step_um[ch] / SCALE[ch] for ch in range(2)]  # volts per pixel
        self.steps = [0, 0]  # _update() reads the real position, if connected
        step_text = ", ".join(f"{AXES[ch]} {self.step_um[ch]:g} µm = {self.step_v[ch] * 1000:.2f} mV"
                              for ch in range(2))
        range_text = ", ".join(f"{AXES[ch]} {_range_text(*self.bounds_um[ch])}"
                               for ch in range(2))
        self.ui.help.setText(f"One click = one pixel ({step_text}).\n"
                             f"Hold to repeat. Range: the scan grid,\n{range_text}.")
        self._show_error("")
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
            here = self.steps[ch] * self.step_um[ch]
            where = "outside" if outside > EPS_UM else "at the edge of"
            self._show_error(f"{AXES[ch]} is {where} the scan grid ({here:+.2f} µm). "
                             f"{AXES[ch]} range: {_range_text(*self.bounds_um[ch])}.")
            return False
        return self._move(steps)

    def _outside_um(self, ch, steps):
        """How far outside the scan grid the position is; 0 inside it."""
        lo, hi = self.bounds_um[ch]
        um = steps * self.step_um[ch]
        return max(lo - um, um - hi, 0.0)

    def _in_bounds(self, ch, steps):
        return self._outside_um(ch, steps) <= EPS_UM

    def _show_error(self, text):
        self.ui.errorLabel.setText(text)

    # --- Go to ----------------------------------------------------------------
    def go_to(self):
        if not self.session.ready:
            return
        used = self._used()  # an axis without a channel stays at 0
        try:
            target_um = [float(entry.text()) if used[ch] else 0.0
                         for ch, entry in enumerate(self.targets)]
            steps = [round(um / self.step_um[ch]) for ch, um in enumerate(target_um)]
        except (ValueError, OverflowError):  # round() refuses nan and inf
            if all(used):
                self._show_error("X and Y must be numbers in µm, e.g. 1.2 and -0.5.")
            else:
                self._show_error(f"{AXES[used.index(True)]} must be a number in µm, e.g. 1.2.")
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

    def _used(self):
        """[X, Y]: whether each axis has a channel on the connected device."""
        return [self.axes is not None and self.axes[axis] is not None for axis in AXES]

    def _move(self, steps):
        """Set X and Y to `steps` pixels; returns True on success."""
        if not self.session.ready:
            return False
        x, y = (steps[ch] * self.step_v[ch] for ch in range(2))
        outputs = to_outputs(self.axes, x, y)
        if self._write(lambda: self.session.device.set_dc(*outputs)):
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
        self.axes = axis_channels(s.device.ao_channels) if s.connected else None
        used = self._used()
        for axis, text_label in zip(AXES, self.axis_labels):
            text_label.setText(label(axis, self.axes))
        for ch, widgets in enumerate(self.axis_widgets):
            for widget in widgets:
                widget.setEnabled(used[ch] or not s.connected)
        # The error label sits outside `inputs`, so it stays red
        ui.inputs.setEnabled(s.ready and any(used))
        if not ui.inputs.isEnabled():
            self._stop_repeat()

        if s.connected and not s.busy:
            # Follow the real outputs: a loopback run or reconnect leaves them at 0 V
            position = from_outputs(self.axes, s.device.last_output)
            self.steps = [0 if v is None else round(v / self.step_v[ch])
                          for ch, v in enumerate(position)]
        for ch, value_label in enumerate(self.value_labels):
            v = self.steps[ch] * self.step_v[ch]
            value_label.setText(f"{v:+.4f} V ({v * SCALE[ch]:+.2f} µm)")

        if s.busy:
            ui.outputStatus.setText("Outputs busy (playing a signal)…")
        elif s.connected and not any(used):
            ui.outputStatus.setText(f"The {s.device.kind} has no analog output for X or Y.")
        elif s.connected:
            position = from_outputs(self.axes, s.device.last_output)
            ui.outputStatus.setText("Outputs now: " + ", ".join(
                f"{label(axis, self.axes)} = {position[ch]:+.4f} V"
                for ch, axis in enumerate(AXES) if used[ch]))
        else:
            ui.outputStatus.setText("Connect a waveform generator in Instruments > Waveform Generator.")
