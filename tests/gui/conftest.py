"""
GUI tests (pytest-qt). They run without a screen (Qt's offscreen platform;
test_first_window.py opens the first window on the real one for a moment)
and never touch real hardware: nothing calls App.loader.start() on
real ports, and only the simulated mioDAQ is opened.
"""

import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_API", "pyside6")

import tempfile  # noqa: E402
from pathlib import Path  # noqa: E402

import pytest  # noqa: E402

from app import config, settings, theme  # noqa: E402

# Never the user's own theme choice, whatever a test does (see theme_file)
theme.CHOICE_FILE = Path(tempfile.mkdtemp()) / "settings.toml"
theme.OLD_CHOICE_FILE = theme.CHOICE_FILE.with_name("theme.txt")


@pytest.fixture(autouse=True)
def theme_file(tmp_path, monkeypatch):
    """The theme switch saves its choice in a temporary file, not the user's,
    and the look is put back after the test."""
    monkeypatch.setattr(theme, "CHOICE_FILE", tmp_path / "settings.toml")
    monkeypatch.setattr(theme, "OLD_CHOICE_FILE", tmp_path / "theme.txt")
    choice = theme.CHOICE
    yield theme.CHOICE_FILE
    if theme.CHOICE != choice:
        from PySide6.QtWidgets import QApplication

        from app.gui.style import set_theme
        set_theme(QApplication.instance(), choice)


@pytest.fixture(autouse=True)
def scan_file(tmp_path, monkeypatch):
    """The Imaging page saves the scan in a temporary file, and the scan is put
    back after the test."""
    monkeypatch.setattr(settings, "SETTINGS_FILE", tmp_path / "settings.toml")
    for name in settings.SCAN_SETTINGS:
        monkeypatch.setattr(config, name, getattr(config, name))
    return settings.SETTINGS_FILE


@pytest.fixture(autouse=True)
def driver_problem(monkeypatch):
    """The NI driver counts as working, whatever this PC has. A test calls
    driver_problem(text) to make it fail, before it creates the DeviceSession."""
    import app.hardware.miodaq as miodaq

    def set_problem(text):
        monkeypatch.setattr(miodaq, "driver_problem", lambda: text)
    set_problem(None)
    return set_problem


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
