"""
ScopePanel: base for the MicroScope panels. Greys its inputs out while the
session is not ready or one of its `devices` failed to load, and calls refresh() after every session change so the
panel can show the current values.

Helpers shared by the panels: NOT_LOADED, range_text, set_choices.
"""

from PySide6.QtWidgets import (QAbstractSpinBox, QCheckBox, QComboBox, QGroupBox,
                               QLineEdit, QPushButton, QRadioButton)

from app.gui.microscope.session import show_error

INPUTS = (QPushButton, QLineEdit, QComboBox, QAbstractSpinBox, QCheckBox, QRadioButton)


class ScopePanel(QGroupBox):
    # Device labels the panel writes to; its inputs stay greyed out while any
    # of them failed to load (as all do when their hub fails).
    devices = ()

    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.session = session

    def start(self):
        """Call at the end of the subclass __init__, once the widgets exist."""
        self.session.subscribe(self._update)
        self._update()

    def _update(self):
        s = self.session
        self.set_inputs_enabled(s.ready and not any(d in s.failed for d in self.devices))
        self.refresh()

    def set_inputs_enabled(self, enabled):
        """Enable / grey out the inputs; labels keep their colour."""
        for kind in INPUTS:
            for child in self.findChildren(kind):
                child.setEnabled(enabled)

    def refresh(self):
        """Show the session's current values (override)."""

    def write(self, label, /, **kwargs):
        self.session.write(label, **kwargs)

    @staticmethod
    def number(text, name, kind=float):
        """Parse a typed number; shows an error and returns None if invalid."""
        try:
            return kind(text.strip())
        except ValueError:
            what = "a whole number" if kind is int else "a number"
            show_error(ValueError(f"{name} must be {what}, got {text!r}."))
            return None


NOT_LOADED = "Not loaded (see the Read panel)."


def range_text(lo, hi, unit=""):
    if lo is None and hi is None:
        return "no limit"
    lo_text = "–∞" if lo is None else f"{lo:g}"
    hi_text = "∞" if hi is None else f"{hi:g}"
    return f"{lo_text} to {hi_text}{unit}"


def set_choices(combo, choices, current):
    """Offer `choices` in a combo box. Keeps the user's selection if it is
    still offered, otherwise selects `current` (the device's value)."""
    choices = [str(c) for c in choices]
    selected = combo.currentText()
    if [combo.itemText(i) for i in range(combo.count())] != choices:
        combo.blockSignals(True)
        combo.clear()
        combo.addItems(choices)
        combo.blockSignals(False)
    combo.setCurrentText(selected if selected in choices else str(current))
