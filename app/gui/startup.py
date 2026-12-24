"""
The first steps of starting the GUI: the command line options and the Qt
application. Kept out of app.py, which takes seconds to import, so the loading
screen can open before that.
"""

import argparse
import ctypes
import sys
from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from app.gui.style import STYLE, apply_style

LOGO = Path(__file__).parent / "assets" / "logo.ico"
APP_ID = "QuantumController.GUI"  # what Windows groups taskbar buttons by


def parse_args(argv=None):
    """(options, the arguments left for Qt)"""
    parser = argparse.ArgumentParser(description="Quantum Controller GUI")
    parser.add_argument("--debug", action="store_true",
                        help="also show the signal configuration (in Instruments > "
                             "Waveform Generator) and the Devices tab, and offer "
                             "simulated instruments")
    return parser.parse_known_args(argv)


def make_application(argv=None):
    """The QApplication with the app-wide style and logo (reuses a running one)."""
    if sys.platform == "win32" and not getattr(sys, "frozen", False):
        # Otherwise the taskbar shows Python's icon. Must be before any window opens.
        # Not in the built exe: it has the logo itself, and an ID of its own would
        # keep its taskbar button apart from the shortcut and any pin.
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
    app = QApplication.instance()
    if app is None:
        QApplication.setStyle(STYLE)  # before the app is made, so -style still overrides it
        app = QApplication(argv if argv is not None else sys.argv)
    apply_style(app)
    app.setWindowIcon(QIcon(str(LOGO)))  # title bar and taskbar, for every window
    return app
