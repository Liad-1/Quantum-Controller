"""
MainWindow: the app's one window. It opens at once with the loading panel
(loading_screen.py), and shows the app itself (app.py) in its place when the
panel is done.

It opens before the rest of the app is imported, so it must not import
anything slow (app.py, the instrument drivers, qtbase).
"""

from PySide6.QtCore import QEventLoop, QSize
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget

from app.gui.loading_screen import LoadingScreen
from app.gui.title_page import TITLE

SIZE = QSize(1500, 1000)  # as in main_window.ui; all text of every page fits
TITLE_BAR = 40            # about its height, to keep it on the screen


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(TITLE)
        self._place()
        self.app = None  # App, once it is built
        self.loading = LoadingScreen()
        self.pages = QStackedWidget()
        self.pages.addWidget(self.loading)
        self.setCentralWidget(self.pages)

    def _place(self):
        """Open at SIZE, or as much of it as the screen has room for, centered."""
        room = self.screen().availableGeometry().adjusted(0, TITLE_BAR, 0, 0)
        self.resize(SIZE.boundedTo(room.size()))
        self.move(room.x() + (room.width() - self.width()) // 2,
                  room.y() - TITLE_BAR + (room.height() - self.height()) // 2)

    def show_now(self):
        """Show and draw the window before the event loop runs."""
        self.show()
        QApplication.processEvents(QEventLoop.ProcessEventsFlag.ExcludeUserInputEvents)

    def load(self, app):
        """Connect the devices of `app` (an App), then show it."""
        self.app = app
        self.pages.addWidget(app)
        self.loading.follow(app.loader)
        self.loading.done.connect(lambda: self.pages.setCurrentWidget(app))
        app.loader.start()

    def closeEvent(self, event):
        if self.app is not None:
            self.app.close()  # shuts the devices down, also while still loading
        super().closeEvent(event)
