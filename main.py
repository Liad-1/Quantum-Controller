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

from app import config  # noqa: E402
from app.gui.app import App, make_application, parse_args  # noqa: E402
from app.gui.qtbase import show_error  # noqa: E402
from app.hardware.requirements import missing_requirements  # noqa: E402
from app.waveforms.raster import ScanConfigError, get_scan  # noqa: E402


def main():
    args, qt_args = parse_args()
    qt_app = make_application(sys.argv[:1] + qt_args)
    if config.SETTINGS_ERROR:
        # Don't start with other limits or calibration than the user asked for
        show_error("Settings", config.SETTINGS_ERROR)
        sys.exit(1)
    missing = missing_requirements()
    if missing:
        # Checked on every start, so this shows until everything is installed
        show_error("Missing requirements", "Quantum Controller can't start:\n\n"
                   + "\n\n".join(missing))
        sys.exit(1)
    try:
        get_scan()  # check the scan grid before any window opens
    except ScanConfigError as err:
        # The scan grid needs more voltage than the outputs allow: don't start
        show_error("Scan settings", err)
        sys.exit(1)
    window = App(debug=args.debug)
    window.show()
    sys.exit(qt_app.exec())


if __name__ == "__main__":
    main()
