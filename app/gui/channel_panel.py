"""
ChannelPanel: signal selector and parameters for one analog output channel.
Layout: app/gui/ui/channel_panel.ui.
"""

import math

from PySide6.QtWidgets import QGroupBox

from app.gui.ui.ui_channel_panel import Ui_ChannelPanel
from app.waveforms.signals import USES_PARAMS

PARAMS = ("amplitude", "frequency", "offset")


class ChannelPanel(QGroupBox):
    """Signal selector and parameters for one analog output channel."""

    def __init__(self, title, default_signal, options, parent=None):
        super().__init__(parent)
        self.ui = Ui_ChannelPanel()
        self.ui.setupUi(self)
        self.setTitle(title)
        self.enabled = True
        self.entries = {key: getattr(self.ui, key) for key in PARAMS}

        self.ui.signal.addItems(list(options))
        self.ui.signal.setCurrentText(default_signal)
        self.ui.signal.activated.connect(lambda _index: self._update_state())
        self._update_state()

    def signal(self):
        """The selected signal name."""
        return self.ui.signal.currentText()

    def set_enabled(self, enabled):
        """Unlock or lock (grey out) the whole panel."""
        self.enabled = enabled
        self._update_state()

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
