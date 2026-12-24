"""
The whole run of the Quantum Controller GUI, from the command line to exit:

    app = Application()   # opens the window (loading panel), checks the settings, builds the app
    app.show()            # connects the devices and runs; exits when the window is closed

The window is MainWindow, in app/gui/main_window.py; what it shows after the
loading panel is App, in app/gui/app.py.
"""

import ctypes
import os
import sys
from ctypes import wintypes

from app import __version__, settings

settings.start_log(__version__)  # first, so it also catches errors while importing

from PySide6.QtCore import QThreadPool  # noqa: E402

from app import config  # noqa: E402
from app.gui.main_window import MainWindow  # noqa: E402
from app.gui.startup import make_application, parse_args  # noqa: E402

EXIT_WAIT_MS = 2000


class Application:
    def __init__(self):
        """Exits with an error message if the settings can't be used."""
        args, qt_args = parse_args()
        self.qt_app = make_application(sys.argv[:1] + qt_args)
        self.window = MainWindow()
        self.window.show_now()

        # Imported only now: these take seconds, with the window already up
        from app.gui.app import App
        from app.hardware.mydaq import driver_problem

        _check_settings()
        # Without the NI driver the app still opens; what needs it is greyed out
        self.app = App(debug=args.debug, daq_problem=driver_problem())

    def show(self):
        """Scan the ports and connect the devices it knows, then show the app in
        the window; run until the window is closed, then exit."""
        self.window.load(self.app)
        leave(self.qt_app.exec())


def _check_settings():
    """Before the app is shown: exit if the settings or the scan grid are wrong."""
    from app.gui.qtbase import show_error
    from app.waveforms.raster import ScanConfigError, get_scan

    if config.SETTINGS_ERROR:
        # Don't start with other limits or calibration than the user asked for
        show_error("Settings", config.SETTINGS_ERROR)
        sys.exit(1)
    try:
        get_scan()
    except ScanConfigError as err:
        # The scan grid needs more voltage than the outputs allow: don't start
        show_error("Scan settings", err)
        sys.exit(1)


def leave(code):
    """End the program. The window has closed, so the devices are shut down
    already; only a search for devices may still run. The NI driver can hold one
    for minutes (while its NI Device Loader service is stopped), and Python would
    wait for it with the window long gone: after EXIT_WAIT_MS, end without it."""
    if not QThreadPool.globalInstance().waitForDone(EXIT_WAIT_MS):
        for stream in (sys.stdout, sys.stderr):
            if stream is not None:  # None without a console
                stream.flush()
        _end_process(code)
    sys.exit(code)


def _end_process(code):
    """End at once, whatever is still running. On Windows os._exit still runs the
    cleanup of the loaded DLLs, where Qt warns "QThreadStorage: entry 1 destroyed
    before end of thread"; TerminateProcess skips that."""
    if sys.platform == "win32":
        kernel32 = ctypes.WinDLL("kernel32")
        kernel32.GetCurrentProcess.restype = wintypes.HANDLE
        kernel32.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]
        kernel32.TerminateProcess(kernel32.GetCurrentProcess(), code)
    os._exit(code)
