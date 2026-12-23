"""
ChannelPanel: one LED channel (A-D) of the pE-4000: which of its four LEDs is
in use, its intensity, on / off, whether the all-selected buttons switch it,
and whether its intensity follows the analogue input.
Layout: app/gui/ui/coolled_channel_panel.ui.
"""

from app.gui.coolled.base import LightPanel, set_quietly
from app.gui.ui.ui_coolled_channel_panel import Ui_CoolLEDChannelPanel
from app.hardware.coolled import WAVELENGTHS


class ChannelPanel(LightPanel):
    def __init__(self, session, channel, parent=None):
        super().__init__(session, parent)
        self.channel = channel
        self.ui = ui = Ui_CoolLEDChannelPanel()
        ui.setupUi(self)
        self.setTitle(f"Channel {channel}")
        for nm in WAVELENGTHS[channel]:
            ui.wavelength.addItem(f"{nm} nm" + _note(nm), nm)

        ui.loadButton.clicked.connect(
            lambda: self.session.do("load", ui.wavelength.currentData()))
        # Without tracking, the slider's value changes on release (or a key / click
        # step), not while it is dragged: only then is the intensity sent.
        ui.levelSlider.setTracking(False)
        ui.levelSlider.sliderMoved.connect(lambda v: set_quietly(ui.level, v))
        ui.levelSlider.valueChanged.connect(self._set_level)
        ui.level.valueChanged.connect(self._set_level)  # Enter or arrows (no keyboard tracking)
        self._shown_nm = None  # the loaded LED the select box last followed
        ui.onButton.clicked.connect(lambda: self._set(on=True))
        ui.offButton.clicked.connect(lambda: self._set(on=False))
        ui.selected.clicked.connect(lambda checked: self._set(selected=checked))
        ui.analogue.clicked.connect(
            lambda checked: self.session.do("set_analogue", channel, checked))
        self.start()

    def _set(self, **kwargs):
        self.session.do("set_channel", self.channel, **kwargs)

    def _set_level(self, level):
        set_quietly(self.ui.levelSlider, level)
        set_quietly(self.ui.level, level)
        self._set(level=level)

    def refresh(self, unit):
        ui, ch = self.ui, self.channel
        state, nm = unit.channels.get(ch), unit.loaded.get(ch)
        if nm is not None and nm != self._shown_nm:
            # Follow the unit only when its LED changes, so a choice not yet
            # applied with Use this LED isn't undone by the next read
            ui.wavelength.setCurrentIndex(max(0, ui.wavelength.findData(nm)))
            self._shown_nm = nm
        set_quietly(ui.analogue, unit.analogue.get(ch, False))
        if state is None:
            ui.now.setText("Now: unknown")
            return
        set_quietly(ui.levelSlider, state.level)
        set_quietly(ui.level, state.level)
        set_quietly(ui.selected, state.selected)
        lit = "ON" if state.on else "off"
        source = "set by the analogue input" if unit.analogue.get(ch) else f"{state.level}%"
        picked = "selected" if state.selected else "not selected"
        ui.now.setText(f"Now: {nm or '?'} nm, {lit}, {source}, {picked}")


def _note(nm):
    if nm < 400:
        return " (UV)"
    if nm > 700:
        return " (near-IR, invisible)"
    return ""
