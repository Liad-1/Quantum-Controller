"""
LoadingScreen: what the main window shows while the app starts. It lists each port as it
is scanned, what was found there, and whether that was skipped or loaded
(auto_loader.py). The app takes its place by itself only once every supported
device is loaded. Otherwise the screen stays, and says what is missing, until
"Open the app now" is pressed; loading still running goes on in the background.

It is shown before the rest of the app is imported, so it must not import
anything slow (the instrument drivers, qtbase).
"""

from PySide6.QtCore import QTimer, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (QAbstractItemView, QHBoxLayout, QHeaderView, QLabel,
                               QProgressBar, QPushButton, QTableWidget, QTableWidgetItem,
                               QVBoxLayout, QWidget)

from app import theme
from app.gui.title_page import TitlePage

# What a row can be; the value is its color in app/theme.py
SCANNING, LOADING, SKIPPED, LOADED, FAILED = "TEXT", "ACCENT", "MUTED", "OK", "WARN"

SHOW_RESULT_MS = 2000  # how long the finished list stays when everything is loaded


class LoadingScreen(QWidget):
    done = Signal()  # show the app (emitted once)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._left = False
        picture = TitlePage()
        picture.setFixedHeight(220)
        self.headline = QLabel("Starting…")
        font = self.headline.font()
        font.setPointSizeF(font.pointSizeF() * 1.3)
        self.headline.setFont(font)
        self.bar = QProgressBar()
        self.bar.setRange(0, 0)  # moving: how much there is to do is not known yet
        self.bar.setTextVisible(False)
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Port", "Found", "Result"])
        self.table.verticalHeader().hide()
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.open_button = QPushButton("Open the app now")
        self.open_button.setToolTip("Loading goes on in the background.")
        self.open_button.setEnabled(False)  # until there is an app to open
        self.open_button.clicked.connect(self._leave)

        body = QVBoxLayout()
        body.setContentsMargins(16, 12, 16, 16)
        body.addWidget(self.headline)
        body.addWidget(self.bar)
        body.addWidget(self.table, 1)
        buttons = QHBoxLayout()
        buttons.addStretch(1)
        buttons.addWidget(self.open_button)
        body.addLayout(buttons)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(picture)
        layout.addLayout(body, 1)

    def follow(self, loader):
        """Show the progress of an AutoLoader."""
        self.headline.setText("Looking for ports…")
        self.open_button.setEnabled(True)
        loader.ports_listed.connect(lambda count: self.bar.setRange(0, count + 1))
        loader.row_added.connect(self._add_row)
        loader.row_changed.connect(self._change_row)
        loader.finished.connect(self._finish)

    def _add_row(self, port, found):
        row = self.table.rowCount()
        self.table.insertRow(row)
        for column, text in enumerate((port, found, "")):
            self.table.setItem(row, column, QTableWidgetItem(text))
        self.bar.setValue(min(row, self.bar.maximum()))

    def _change_row(self, row, state, text):
        item = self.table.item(row, 2)
        item.setText(text)
        item.setForeground(QColor(getattr(theme, state)))
        if state == SCANNING:
            self.headline.setText(f"Scanning {self.table.item(row, 0).text()}…")
        elif state == LOADING:
            self.headline.setText(text)
        self.table.scrollToItem(item)

    def _finish(self, loaded, missing):
        self.bar.setRange(0, 1)
        self.bar.setValue(1)
        if missing:  # never leave by itself: the user must see it
            self.headline.setText(f"Not loaded: {', '.join(missing)}")
            return
        self.headline.setText(f"Loaded: {', '.join(loaded)}")
        QTimer.singleShot(SHOW_RESULT_MS, self, self._leave)

    def _leave(self):
        if not self._left:
            self._left = True
            self.done.emit()
