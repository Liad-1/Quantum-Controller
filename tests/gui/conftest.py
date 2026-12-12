"""
GUI tests (pytest-qt). They run without a screen (Qt's offscreen platform)
and never touch real hardware: windows are built with auto_connect=False and
only the simulated myDAQ is opened.
"""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_API", "pyside6")

import pytest  # noqa: E402


@pytest.fixture
def errors(monkeypatch):
    """Error dialogs are recorded as (title, text) instead of shown (a modal
    dialog would block the test)."""
    shown = []

    def record(title, text, parent=None):
        shown.append((title, str(text)))

    import app.gui.qtbase as qtbase
    monkeypatch.setattr(qtbase.QMessageBox, "critical",
                        lambda parent, title, text: record(title, text))
    return shown
