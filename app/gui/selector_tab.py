"""
SelectorTab: a select box that chooses which of its pages is shown.
Layout: app/gui/ui/selector_tab.ui.
"""

from PySide6.QtWidgets import QWidget

from app.gui.ui.ui_selector_tab import Ui_SelectorTab


class SelectorTab(QWidget):
    def __init__(self, label, parent=None):
        super().__init__(parent)
        self.ui = Ui_SelectorTab()
        self.ui.setupUi(self)
        self.ui.label.setText(label)
        self.ui.selector.currentIndexChanged.connect(self.ui.pages.setCurrentIndex)

    def add_page(self, name, page):
        """Add `page`, shown while `name` is selected (the first one at start)."""
        self.ui.pages.addWidget(page)  # before the name, which may select it
        self.ui.selector.addItem(name)
