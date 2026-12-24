"""
The whole run of the Quantum Controller GUI, from the command line to exit:

    app = Application()   # checks the settings, builds the main window
    app.show()            # shows it, returns to the system when it is closed

The main window itself is App, in app/gui/app.py.
"""

import sys

from app import __version__, settings

settings.start_log(__version__)  # first, so it also catches errors while importing

from app import config  # noqa: E402
from app.gui.app import App, make_application, parse_args  # noqa: E402
from app.gui.qtbase import show_error  # noqa: E402
from app.hardware.mydaq import driver_problem  # noqa: E402
from app.waveforms.raster import ScanConfigError, get_scan  # noqa: E402


class Application:
    def __init__(self):
        """Exits with an error message if the settings can't be used."""
        args, qt_args = parse_args()
        self.qt_app = make_application(sys.argv[:1] + qt_args)
        _check_settings()
        # Without the NI driver the app still opens; what needs it is greyed out
        self.window = App(debug=args.debug, daq_problem=driver_problem())

    def show(self):
        """Show the main window and run until it is closed, then exit."""
        self.window.show()
        sys.exit(self.qt_app.exec())


def _check_settings():
    """Before any window opens: exit if the settings or the scan grid are wrong."""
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
