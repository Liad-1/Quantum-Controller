"""
ThemeSwitch: the button at the top right of the main window (the tab bar's
corner, so it shows on every tab) that chooses the look: System (follow
Windows), Light or Dark. It switches at once (style.set_theme) and the
choice is remembered for the next start (app/theme.py).
"""

from PySide6.QtGui import QAction, QActionGroup
from PySide6.QtWidgets import QApplication, QMenu, QToolButton

from app import theme
from app.gui.style import set_theme

LABELS = {"system": "◐  System", "light": "☀  Light", "dark": "☾  Dark"}


class ThemeSwitch(QToolButton):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("themeSwitch")
        self.setToolTip("Light or dark look. System follows Windows' app mode.")
        self.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        self.setAutoRaise(True)

        menu = QMenu(self)
        group = QActionGroup(self)  # one choice at a time
        self.actions_by_choice = {}
        for choice in theme.CHOICES:
            action = QAction(LABELS[choice], self, checkable=True)
            action.triggered.connect(lambda _checked, c=choice: self.choose(c))
            group.addAction(action)
            menu.addAction(action)
            self.actions_by_choice[choice] = action
        self.setMenu(menu)
        self._show_choice()

    def choose(self, choice):
        if choice != theme.CHOICE:
            set_theme(QApplication.instance(), choice)
        self._show_choice()

    def _show_choice(self):
        self.setText(LABELS[theme.CHOICE])
        self.actions_by_choice[theme.CHOICE].setChecked(True)
