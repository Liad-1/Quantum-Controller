"""
MainWindow: the app's one window. It opens at once with the loading panel
(loading_screen.py), and shows the app itself (app.py) in its place when the
panel is done.

It opens before the rest of the app is imported, so it must not import
anything slow (app.py, the instrument drivers, qtbase).
"""

from PySide6.QtCore import QEventLoop
from PySide6.QtWidgets import QApplication, QMainWindow, QStackedWidget

from app.gui.loading_screen import LoadingScreen
from app.gui.title_page import TITLE


class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(TITLE)
        self.resize(1350, 750)  # as in main_window.ui
        self.app = None  # App, once it is built
        self.loading = LoadingScreen()
        self.pages = QStackedWidget()
        self.pages.addWidget(self.loading)
        self.setCentralWidget(self.pages)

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
