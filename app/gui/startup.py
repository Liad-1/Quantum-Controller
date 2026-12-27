"""
The first steps of starting the GUI: the command line options, the Qt
application and the check of the settings. Kept out of app.py, which takes
seconds to import, so the loading screen can open before that.
"""

import argparse
import ctypes
import sys
from ctypes import wintypes
from pathlib import Path

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from app import config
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
    if not isinstance(app, QApplication):  # None; instance() is typed as QCoreApplication
        QApplication.setStyle(STYLE)  # before the app is made, so -style still overrides it
        app = QApplication(argv if argv is not None else sys.argv)
    apply_style(app)
    app.setWindowIcon(QIcon(str(LOGO)))  # title bar and taskbar, for every window
    return app


def set_class_icon(window):
    """Give the window's class the logo too. Call it before the window is shown.

    The taskbar asks a window for its icon, but the app can't answer while it
    imports the rest of itself, which takes long on the first start after a while.
    Windows then uses the icon of the window's class, which it can read without
    the app; Qt leaves that at the generic one."""
    if sys.platform != "win32" or QApplication.platformName() != "windows":
        return
    user32 = ctypes.WinDLL("user32")
    user32.LoadImageW.restype = wintypes.HANDLE
    user32.LoadImageW.argtypes = [wintypes.HINSTANCE, wintypes.LPCWSTR, wintypes.UINT,
                                  ctypes.c_int, ctypes.c_int, wintypes.UINT]
    user32.SetClassLongPtrW.restype = ctypes.c_void_p
    user32.SetClassLongPtrW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_void_p]
    # (the size: SM_CXICON, SM_CXSMICON; the place: GCLP_HICON, GCLP_HICONSM)
    for metric, place in ((11, -14), (49, -34)):
        size = user32.GetSystemMetrics(metric)
        # IMAGE_ICON, LR_LOADFROMFILE. Never freed: the class uses it until the app ends
        icon = user32.LoadImageW(None, str(LOGO), 1, size, size, 0x10)
        if icon:
            user32.SetClassLongPtrW(int(window.winId()), place, icon)


def check_settings():
    """Before the app is shown: exit if the settings can't be used. A scan
    that needs too much voltage is only refused when it is run (loopback_panel.py).
    Call it with the window already up: its imports take a while."""
    from app.gui.qtbase import show_error
    from app.waveforms.raster import ScanConfigError, get_scan

    if config.SETTINGS_ERROR:
        # Don't start with other limits or calibration than the user asked for
        show_error("Settings", config.SETTINGS_ERROR)
        sys.exit(1)
    try:
        get_scan()
    except ScanConfigError as err:
        # RASTER_DIRECTION in config.py is wrong: there is no scan to show
        show_error("Scan settings", err)
        sys.exit(1)
