"""
PropertiesPanel: the read side. Lists every property of every loaded device
in pymmcore-widgets' DevicePropertyTable, read-only (changes go through the
write panels). The table follows the core's property-change events, so it
updates after every write; "Read all" re-reads every instrument (the values
the write panels show) and rebuilds the table from the devices.
Instruments that failed to load are listed in red above the table.
Layout: app/gui/ui/properties_panel.ui.
"""

from PySide6.QtGui import QColor

from app.gui.microscope.base import ScopePanel
from app.gui.ui.ui_properties_panel import Ui_PropertiesPanel
from app.theme import BUTTON, TEXT
from pymmcore_widgets.device_properties import DevicePropertyTable


class PropertiesPanel(ScopePanel):
    def __init__(self, session, parent=None):
        super().__init__(session, parent)
        self.ui = ui = Ui_PropertiesPanel()
        ui.setupUi(self)
        self.table = None
        self._built_for = None  # the Microscope the table was built for

        ui.readButton.clicked.connect(self._read)
        ui.filter.textChanged.connect(lambda _text: self._apply_filter())
        session.closing.connect(self._clear)
        self.start()

    def set_inputs_enabled(self, enabled):
        self.ui.readButton.setEnabled(enabled)  # the filter always works

    def _read(self):
        self.session.read(None, on_done=self._build)

    def refresh(self):
        s, ui = self.session, self.ui
        if not s.connected:
            self._clear()
        elif self._built_for is not s.scope:
            self._build()
        failed = "\n".join(f"✗ {label}: failed to load - {error}"
                           for label, error in s.failed.items())
        ui.failed.setText(failed)
        ui.failed.setVisible(bool(failed))
        ui.placeholder.setVisible(self.table is None)

    def _build(self):
        self._clear()
        self.table = DevicePropertyTable(enable_property_widgets=False, mmcore=self.session.core)
        _apply_theme(self.table)
        self.ui.tableLayout.addWidget(self.table)
        self._built_for = self.session.scope
        self._apply_filter()
        self.ui.placeholder.setVisible(False)

    def _apply_filter(self):
        if self.table is not None:
            self.table.filterDevices(self.ui.filter.text().strip())

    def _clear(self):
        if self.table is not None:
            self.ui.tableLayout.removeWidget(self.table)
            self.table.setParent(None)
            self.table.deleteLater()
            self.table = None
        self._built_for = None
        self.ui.placeholder.setVisible(True)


def _apply_theme(table):
    """The table marks read-only properties in a light gray, unreadable with the
    theme's light text; and its values are disabled, but still there to be read."""
    for row in range(table.rowCount()):
        item, value = table.item(row, 0), table.cellWidget(row, 1)
        read_only = item.data(table.PROP_ROLE).isReadOnly()
        if read_only:
            item.setBackground(QColor(BUTTON))
        if value is not None:
            background = f"background: {BUTTON};" if read_only else ""
            value.setStyleSheet(f"QLabel {{ {background} }} *:disabled {{ color: {TEXT}; }}")
