"""
The main window of the Quantum Controller GUI.

Tabs:
  * Scan config - choose a scan mode. Starts on a blank choice that shows the
    app's name; Imaging sets X / Y by hand, and sends the scan signal
    while recording it back; G2 and Lifetime are still empty.
  * Instruments - choose an instrument (Waveform Generator, NikonTE2000,
    Time Tagger, Light Source) to connect and configure it. Light Source has
    its own select box of light sources: for now only the CoolLED pE-4000. With
    --debug, the Waveform Generator's analog outputs are set with the signal
    configuration (signal_tab.py), which also chooses the signal Imaging sends.
  * Devices (only with --debug) - which instruments were found at start-up.

At the top right, beside the tabs, the theme switch (theme_switch.py)
chooses the look: System, Light or Dark.

Without the NI-DAQmx driver (daq_problem) the app still opens: the
waveform generator's controls, and Imaging's, are greyed out with a message
saying why (in debug mode the simulated device still works).

At start-up the app tries to connect every instrument (device_check.py).
Without --debug, the result decides whether the selected scan is shown as
online or offline (SCAN_REQUIREMENTS in config.py).

Layout: app/gui/ui/main_window.ui.

Run from the project root:

    python -m app.gui.app [--debug]
"""

import argparse
import ctypes
import sys
import traceback
from functools import partial
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget

from app.config import CLOCK_RATE, SCAN_REQUIREMENTS
from app.gui.coolled import CoolLEDPage
from app.gui.device_check import DeviceCheck, DevicesTab
from app.gui.imaging import ImagingPage
from app.gui.microscope import MicroscopeTab
from app.gui.mydaq import DeviceSession, WaveformGeneratorPage
from app.gui.qtbase import set_status
from app.gui.selector_tab import SelectorTab
from app.gui.signal_tab import SignalTab
from app.gui.style import STYLE, apply_style
from app.gui.theme_switch import ThemeSwitch
from app.gui.timetagger import TimeTaggerPage
from app.gui.title_page import TitlePage
from app.gui.ui.ui_main_window import Ui_MainWindow
from app.hardware.mydaq import KINDS, driver_problem

LOGO = Path(__file__).parent / "assets" / "logo.ico"
APP_ID = "QuantumController.GUI"  # what Windows groups taskbar buttons by


class App(QMainWindow):
    def __init__(self, auto_connect=True, debug=False, daq_problem=None):
        """
        auto_connect: connect the instruments once the window is up (tests
            pass False so they never touch the hardware).
        debug: show the signal configuration (in Instruments > Waveform
            Generator) and the Devices tab, and offer simulated instruments.
        daq_problem: why real myDAQs / mioDAQs can't be used on this PC
            (mydaq.driver_problem()), or None if they can.
        """
        super().__init__()
        self.ui = ui = Ui_MainWindow()
        ui.setupUi(self)
        self.theme_switch = ThemeSwitch()  # top right, beside the tabs: on every tab
        ui.tabs.setCornerWidget(self.theme_switch, Qt.Corner.TopRightCorner)

        # The source of the signal Imaging sends, so it exists even when it is
        # not shown. No parent: a child outside a layout would cover the window.
        self.signal_tab = SignalTab()
        self.daq_session = DeviceSession(self)  # shared by Imaging and Waveform Generator

        self.imaging_page = ImagingPage(self.daq_session,
                                        get_signal=self.signal_tab.build_waveform,
                                        clock_rate=CLOCK_RATE,
                                        # debug: the simulated device can still be connected
                                        daq_problem=None if debug else daq_problem)
        self.title_page = TitlePage()
        self.scan_tab = SelectorTab("Mode")
        self.scan_tab.add_page("", self.title_page)  # blank choice, shown at start
        self.scan_tab.add_page("Imaging", self.imaging_page)
        self.scan_tab.add_page("G2", QWidget())  # no controls yet
        self.scan_tab.add_page("Lifetime", QWidget())  # no controls yet
        ui.tabs.addTab(self.scan_tab, "Scan config")

        self.generator_page = WaveformGeneratorPage(
            self.daq_session, auto_connect=auto_connect, simulated=debug,
            signal_tab=self.signal_tab if debug else None, daq_problem=daq_problem)
        self.scope_page = MicroscopeTab(auto_connect=auto_connect)
        self.tagger_page = TimeTaggerPage(auto_connect=auto_connect, simulated=debug)
        self.instruments_tab = SelectorTab("Instrument")
        checked = {"NikonTE2000": self.scope_page, "Time Tagger": self.tagger_page}
        instruments = {"Waveform Generator": self.generator_page, **checked}
        # Light Source: a select box of the light sources the app can drive,
        # each with its own page. Add another one here, in light_sources.
        self.coolled_page = CoolLEDPage(auto_connect=auto_connect, simulated=debug)
        light_sources = {"CoolLED pE-4000": self.coolled_page}
        self.light_page = SelectorTab("Light source")
        for name, page in light_sources.items():
            self.light_page.add_page(name, page)
        checked.update(light_sources)
        # The generator is checked by kind (myDAQ, mioDAQ), the others by name.
        self.device_check = DeviceCheck([*KINDS, *checked], self)
        for name, page in {**instruments, "Light Source": self.light_page}.items():
            self.instruments_tab.add_page(name, page)
        for name, page in checked.items():
            page.checked.connect(partial(self.device_check.report, name))
        self.generator_page.checked.connect(self.device_check.report)
        ui.tabs.addTab(self.instruments_tab, "Instruments")

        if debug:
            ui.tabs.addTab(DevicesTab(self.device_check), "Devices")
        else:
            self.device_check.changed.connect(self._update_scan_status)
            self.scan_tab.ui.selector.currentIndexChanged.connect(self._update_scan_status)

    def _update_scan_status(self):
        """Show whether the selected scan is online: every role it needs has an
        available device."""
        roles = SCAN_REQUIREMENTS.get(self.scan_tab.ui.selector.currentText(), {})
        label, check = self.scan_tab.ui.status, self.device_check
        unfilled = {r: devices for r, devices in roles.items() if check.choose(devices) is None}
        missing = {r: devices for r, devices in unfilled.items() if not check.checking(devices)}
        if not roles:
            set_status(label, "")
        elif missing:
            set_status(label, f"Offline - not available: {_role_names(missing)}", warn=True)
        elif unfilled:
            set_status(label, f"Checking {_role_names(unfilled)}…")
        else:
            set_status(label, "Online", ok=True)

    def closeEvent(self, event):
        # Never leave voltage on the outputs (or an instrument held) when the
        # app closes: a failure in one must not skip the others. Imaging goes
        # first, so a running test ends before its generator is closed.
        for page in (self.imaging_page, self.generator_page, self.scope_page,
                     self.tagger_page, self.coolled_page):
            try:
                page.shutdown()
            except Exception:
                traceback.print_exc()
        super().closeEvent(event)


def _role_names(roles):
    """'Optics (NikonTE2000), Waveform Generator (myDAQ or mioDAQ)'"""
    return ", ".join(role if devices == [role] else f"{role} ({' or '.join(devices)})"
                     for role, devices in roles.items())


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


if __name__ == "__main__":
    args, qt_args = parse_args()
    qt_app = make_application(sys.argv[:1] + qt_args)
    window = App(debug=args.debug, daq_problem=driver_problem())
    window.show()
    sys.exit(qt_app.exec())
