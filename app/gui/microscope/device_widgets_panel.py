"""
DeviceWidgetsPanel: a group of ready-made pymmcore-widgets controls, one row
per device, built on the session's core after each connect and torn down
before each disconnect (the widgets need loaded devices to exist).

    turrets_panel(session) - Nosepiece / OpticalPath / FilterBlock: pick a
                             position by name (PropertyWidget on "Label").
    shutter_panel(session) - Uniblitz shutter: open / close (ShuttersWidget)
                             and the shutter number (PropertyWidget).

These widgets call the core directly on the GUI thread, not through the
session's worker: a move blocks the window until the device is done, and the
change skips Instrument.write()'s checks (Micro-Manager still only offers
the device's allowed values). They are greyed out while the session is busy
so they never talk to the microscope at the same time as a worker call.
Layout: app/gui/ui/device_widgets_panel.ui.
"""

from PySide6.QtWidgets import QLabel

from app.gui.microscope.base import NOT_LOADED, ScopePanel
from app.gui.qtbase import set_status
from app.gui.ui.ui_device_widgets_panel import Ui_DeviceWidgetsPanel

TURRETS = ("Nosepiece", "OpticalPath", "FilterBlock")
SHUTTER = "Uniblitz-Shutter"
NOTE = "Changes apply at once; the window waits while the device moves."


class DeviceWidgetsPanel(ScopePanel):
    def __init__(self, session, title, rows, parent=None):
        """
        rows : [(row text, device label, factory(core) -> QWidget)]
        """
        super().__init__(session, parent)
        self.ui = Ui_DeviceWidgetsPanel()
        self.ui.setupUi(self)
        self.setTitle(title)
        self.rows = rows
        self._built_for = None  # the Microscope the widgets were built for
        self._cells = []        # widgets in the grid (labels and controls)
        self._controls = []     # the controls only (enabled while ready)
        session.closing.connect(self._clear)
        self.start()

    def set_inputs_enabled(self, enabled):
        for widget in self._controls:
            widget.setEnabled(enabled)

    def refresh(self):
        s = self.session
        if not s.connected:
            self._clear()
            set_status(self.ui.note, "Not connected.")
        elif self._built_for is not s.scope:
            self._build()
            set_status(self.ui.note, NOTE)
        self.set_inputs_enabled(s.ready)

    def _build(self):
        self._clear()
        s, grid = self.session, self.ui.rows
        for row, (text, device, factory) in enumerate(self.rows):
            self._add(QLabel(text), row, 0)
            if device in s.failed:
                cell = QLabel("Not loaded")
                set_status(cell, NOT_LOADED, warn=True)
            else:
                try:
                    cell = factory(s.core)
                    self._controls.append(cell)
                except Exception as err:  # e.g. an adapter without that property
                    cell = QLabel()
                    set_status(cell, f"Unavailable: {err}", warn=True)
            self._add(cell, row, 1)
        grid.setColumnStretch(1, 1)
        self._built_for = s.scope

    def _add(self, widget, row, column):
        self.ui.rows.addWidget(widget, row, column)
        self._cells.append(widget)

    def _clear(self):
        """Remove the widgets (before the devices they watch are unloaded)."""
        for widget in self._cells:
            self.ui.rows.removeWidget(widget)
            widget.setParent(None)
            widget.deleteLater()
        self._cells, self._controls = [], []
        self._built_for = None


def _property_widget(device, prop):
    def factory(core):
        from pymmcore_widgets import PropertyWidget
        return PropertyWidget(device, prop, mmcore=core)
    return factory


def _shutter_widget(device):
    def factory(core):
        from pymmcore_widgets import ShuttersWidget
        return ShuttersWidget(device, autoshutter=False, button_text_open="Open",
                              button_text_closed="Closed", mmcore=core)
    return factory


def turrets_panel(session):
    return DeviceWidgetsPanel(session, "Turrets",
                              [(label, label, _property_widget(label, "Label"))
                               for label in TURRETS])


def shutter_panel(session):
    return DeviceWidgetsPanel(session, "Uniblitz shutter", [
        ("Shutter", SHUTTER, _shutter_widget(SHUTTER)),
        ("Shutter number", SHUTTER, _property_widget(SHUTTER, "Shutter Number")),
    ])
