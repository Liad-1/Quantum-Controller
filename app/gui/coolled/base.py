"""
LightPanel: base for the pE-4000 panels. Greys its inputs out while no unit
is connected, and calls refresh() whenever the session falls idle so the
panel shows the unit's current state.

Commands queue up in the session, so the inputs stay usable while one runs.
"""

from PySide6.QtWidgets import (QAbstractSpinBox, QCheckBox, QComboBox, QGroupBox,
                               QPushButton, QSlider)

INPUTS = (QPushButton, QComboBox, QAbstractSpinBox, QCheckBox, QSlider)


class LightPanel(QGroupBox):
    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.session = session

    def start(self):
        """Call at the end of the subclass __init__, once the widgets exist."""
        self.session.subscribe(self._update)
        self._update()

    def _update(self):
        enabled = self.session.connected
        for kind in INPUTS:
            for child in self.findChildren(kind):
                child.setEnabled(enabled)
        # Only once every queued command has run: before that, the unit's state
        # lacks them and redrawing would undo what the user just set
        if enabled and self.session.idle:
            self.refresh(self.session.unit)

    def refresh(self, unit):
        """Show the connected unit's state (override)."""


def set_quietly(widget, value):
    """setValue / setChecked without emitting the signals the panels act on,
    and never while the user is changing that widget."""
    if widget.hasFocus() and isinstance(widget, QAbstractSpinBox):
        return  # being typed in
    if isinstance(widget, QSlider) and widget.isSliderDown():
        return
    widget.blockSignals(True)
    if isinstance(widget, QCheckBox):
        widget.setChecked(value)
    else:
        widget.setValue(value)
    widget.blockSignals(False)
