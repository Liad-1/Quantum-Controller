"""
Entry point for the Quantum Controller GUI.

Run from anywhere:

    python main.py           # Scan config and Instruments tabs
    python main.py --debug   # + Signal Configuration, Devices, simulated instruments
"""

import os
import sys

# Make the project root importable so `app` resolves regardless of the
# current working directory.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import __version__, settings  # noqa: E402

settings.start_log(__version__)  # first, so it also catches errors while importing

from PySide6.QtCore import QThreadPool  # noqa: E402

from app import config  # noqa: E402
from app.gui.main_window import MainWindow  # noqa: E402
from app.gui.startup import make_application, parse_args  # noqa: E402

EXIT_WAIT_MS = 2000


def main():
    args, qt_args = parse_args()
    qt_app = make_application(sys.argv[:1] + qt_args)
    window = MainWindow()
    window.show_now()

    # Imported only now: these take seconds, with the window already up
    from app.gui.app import App
    from app.gui.qtbase import show_error
    from app.hardware.mydaq import driver_problem
    from app.waveforms.raster import ScanConfigError, get_scan

    if config.SETTINGS_ERROR:
        # Don't start with other limits or calibration than the user asked for
        show_error("Settings", config.SETTINGS_ERROR)
        sys.exit(1)
    try:
        get_scan()  # check the scan grid before the app is shown
    except ScanConfigError as err:
        # The scan grid needs more voltage than the outputs allow: don't start
        show_error("Scan settings", err)
        sys.exit(1)
    # Without the NI driver the app still opens; what needs it is greyed out
    app = App(debug=args.debug, daq_problem=driver_problem())
    window.load(app)  # scan the ports and connect the devices it knows, then show it
    leave(qt_app.exec())


def leave(code):
    """End the program. The window has closed, so the devices are shut down
    already; only a search for devices may still run. The NI driver can hold one
    for minutes (while its NI Device Loader service is stopped), and Python would
    wait for it with the window long gone: after EXIT_WAIT_MS, end without it."""
    if not QThreadPool.globalInstance().waitForDone(EXIT_WAIT_MS):
        for stream in (sys.stdout, sys.stderr):
            if stream is not None:  # None without a console
                stream.flush()
        os._exit(code)
    sys.exit(code)


if __name__ == "__main__":
    main()
