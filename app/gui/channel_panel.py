"""
ChannelPanel: signal selector and parameters for one analog output channel.
Layout: app/gui/ui/channel_panel.ui.
"""

import math

from PySide6.QtWidgets import QGroupBox

from app.gui.ui.ui_channel_panel import Ui_ChannelPanel
from app.waveforms.signals import USES_PARAMS, closest_option, make_signal

PARAMS = ("amplitude", "frequency", "offset")


class ChannelPanel(QGroupBox):
    """Signal selector and parameters for one analog output channel."""

    def __init__(self, title, default_signal, options, enabled=True, on_change=None,
                 on_enter=None, parent=None):
        """
        on_change : called after the user picks a signal.
        on_enter  : called when Enter is pressed in a parameter field.
        """
        super().__init__(parent)
        self.ui = Ui_ChannelPanel()
        self.ui.setupUi(self)
        self.setTitle(title)
        self.on_change = on_change
        self.enabled = enabled
        self.entries = {key: getattr(self.ui, key) for key in PARAMS}

        self._set_options(options, default_signal)
        self.ui.signal.activated.connect(lambda _index: self._on_select())
        if on_enter is not None:
            for entry in self.entries.values():
                entry.returnPressed.connect(on_enter)
        self._update_state()

    def signal(self):
        """The selected signal name."""
        return self.ui.signal.currentText()

    def _set_options(self, options, selected):
        combo = self.ui.signal
        combo.blockSignals(True)
        combo.clear()
        combo.addItems(list(options))
        combo.setCurrentText(selected)
        combo.blockSignals(False)

    def set_manual(self, manual, options, pattern, auto_signal):
        """
        Manual: unlock the panel and offer `options`, keeping the closest
        equivalent of the current selection.
        Not manual: lock the panel on `auto_signal`, greyed out.
        """
        self.enabled = manual
        if manual:
            self._set_options(options, closest_option(self.signal(), options, pattern))
        else:
            self._set_options([auto_signal], auto_signal)
        self._update_state()

    def set_enabled(self, enabled):
        """Unlock or lock (grey out) the whole panel."""
        self.enabled = enabled
        self._update_state()

    def _on_select(self):
        self._update_state()
        if self.on_change:
            self.on_change()

    def _update_state(self):
        # Disabling the group box greys out everything in it; a field is only
        # usable when the box is enabled AND the signal uses that parameter.
        self.setEnabled(self.enabled)
        used = USES_PARAMS[self.signal()]
        for key, entry in self.entries.items():
            entry.setEnabled(key in used)

    def params(self):
        """{amplitude, frequency, offset} as numbers; ValueError if one is not."""
        values = {}
        for key, entry in self.entries.items():
            try:
                values[key] = float(entry.text())
            except ValueError:
                raise ValueError(f"{self.title()}: '{entry.text()}' is not a valid {key}")
            if not math.isfinite(values[key]):  # float() accepts "nan" and "inf"
                raise ValueError(f"{self.title()}: {key} must be a finite number, "
                                 f"not '{entry.text()}'")
        return values

    def build(self, scans, clock_rate, pattern):
        return make_signal(self.signal(), scans, clock_rate, pattern, **self.params())
