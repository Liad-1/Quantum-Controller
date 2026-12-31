"""
The start-up device check: which instruments were available when the app
started.

Each instrument page tries to connect once at start-up and reports the result
here. The results are kept for the whole session; connecting or disconnecting
an instrument later does not change them.

DeviceCheck - the results.
DevicesTab  - the list of them, in the main window's Devices tab.
"""

from PySide6.QtCore import QObject, Qt, Signal
from PySide6.QtWidgets import (QAbstractItemView, QHeaderView, QLabel, QTableWidget,
                               QTableWidgetItem, QVBoxLayout, QWidget)

from app.gui.qtbase import set_status


class DeviceCheck(QObject):
    changed = Signal()

    def __init__(self, devices, parent=None):
        """devices : the names of the instruments that will be checked."""
        super().__init__(parent)
        self.results = dict.fromkeys(devices)  # name -> (available, details); None = checking

    def report(self, device, available, details):
        self.results[device] = (available, details)
        self.changed.emit()

    def available(self):
        return [d for d, result in self.results.items() if result and result[0]]

    def choose(self, devices):
        """The first available one of `devices` (a role's, preferred first), or None."""
        return next((d for d in devices if d in self.available()), None)

    def checking(self, devices):
        """True while the check of any of `devices` is still running.
        One the app has no page for is never checked, so it is not available."""
        return any(d in self.results and self.results[d] is None for d in devices)


class DevicesTab(QWidget):
    def __init__(self, check, parent=None):
        super().__init__(parent)
        self.check = check
        self.summary = QLabel()
        self.table = QTableWidget(len(check.results), 3)
        self.table.setHorizontalHeaderLabels(["Device", "Status", "Details"])
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        layout = QVBoxLayout(self)
        layout.addWidget(self.summary)
        layout.addWidget(self.table)
        check.changed.connect(self._update)
        self._update()

    def _update(self):
        for row, (device, result) in enumerate(self.check.results.items()):
            if result is None:
                status, details = "Checking…", ""
            else:
                status, details = "Available" if result[0] else "Not available", result[1]
            for column, text in enumerate((device, status, details)):
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(row, column, item)
        set_status(self.summary, "Available at start-up: "
                                 + (", ".join(self.check.available()) or "none"))
