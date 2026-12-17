"""
The main window of the Quantum Controller GUI.

Tabs:
  * Scan config - choose a scan mode. Starts on a blank choice that shows the
    app's name; Imaging sets ao0 / ao1 by hand, and sends the scan signal
    while recording it back.
  * Instruments - choose an instrument (myDAQ, Microscope, Time Tagger) to
    connect and configure it.
  * Signal Configuration (only with --debug) - choose the signal Imaging sends.

Layout: app/gui/ui/main_window.ui.

Run from the project root:

    python -m app.gui.app [--debug]
"""

import argparse
import sys
import traceback

from PySide6.QtWidgets import QApplication, QMainWindow

from app.config import CLOCK_RATE
from app.gui.imaging import ImagingPage
from app.gui.microscope import MicroscopeTab
from app.gui.mydaq import DeviceSession, MydaqPage
from app.gui.qtbase import STYLESHEET
from app.gui.selector_tab import SelectorTab
from app.gui.signal_tab import SignalTab
from app.gui.timetagger import TimeTaggerPage
from app.gui.title_page import TitlePage
from app.gui.ui.ui_main_window import Ui_MainWindow


class App(QMainWindow):
    def __init__(self, auto_connect=True, debug=False):
        """
        auto_connect: connect the instruments once the window is up (tests
            pass False so they never touch the hardware).
        debug: show the Signal Configuration tab and offer simulated instruments.
        """
        super().__init__()
        self.ui = ui = Ui_MainWindow()
        ui.setupUi(self)

        # The source of the signal Imaging sends, so it exists even when it is
        # not shown. No parent: a child outside a layout would cover the window.
        self.signal_tab = SignalTab()
        self.daq_session = DeviceSession(self)  # shared by Imaging and myDAQ

        self.imaging_page = ImagingPage(self.daq_session,
                                        get_signal=self.signal_tab.build_waveform,
                                        clock_rate=CLOCK_RATE)
        self.title_page = TitlePage()
        self.scan_tab = SelectorTab("Mode")
        self.scan_tab.add_page("", self.title_page)  # blank choice, shown at start
        self.scan_tab.add_page("Imaging", self.imaging_page)
        ui.tabs.addTab(self.scan_tab, "Scan config")

        self.mydaq_page = MydaqPage(self.daq_session, auto_connect=auto_connect,
                                    simulated=debug)
        self.scope_page = MicroscopeTab(auto_connect=auto_connect)
        self.tagger_page = TimeTaggerPage(auto_connect=auto_connect, simulated=debug)
        self.instruments_tab = SelectorTab("Instrument")
        self.instruments_tab.add_page("myDAQ", self.mydaq_page)
        self.instruments_tab.add_page("Microscope", self.scope_page)
        self.instruments_tab.add_page("Time Tagger", self.tagger_page)
        ui.tabs.addTab(self.instruments_tab, "Instruments")

        if debug:
            ui.tabs.addTab(self.signal_tab, "Signal Configuration")

    def closeEvent(self, event):
        # Never leave voltage on the outputs (or an instrument held) when the
        # app closes: a failure in one must not skip the others. Imaging goes
        # first, so a running test ends before its myDAQ is closed.
        for page in (self.imaging_page, self.mydaq_page, self.scope_page, self.tagger_page):
            try:
                page.shutdown()
            except Exception:
                traceback.print_exc()
        super().closeEvent(event)


def parse_args(argv=None):
    """(options, the arguments left for Qt)"""
    parser = argparse.ArgumentParser(description="Quantum Controller GUI")
    parser.add_argument("--debug", action="store_true",
                        help="also show the Signal Configuration tab and offer "
                             "simulated instruments")
    return parser.parse_known_args(argv)


def make_application(argv=None):
    """The QApplication with the app-wide style (reuses a running one)."""
    app = QApplication.instance() or QApplication(argv if argv is not None else sys.argv)
    app.setStyleSheet(STYLESHEET)
    return app


if __name__ == "__main__":
    args, qt_args = parse_args()
    qt_app = make_application(sys.argv[:1] + qt_args)
    window = App(debug=args.debug)
    window.show()
    sys.exit(qt_app.exec())
