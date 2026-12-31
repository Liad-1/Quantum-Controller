"""
The Quantum Controller GUI, shown in the main window (main_window.py) once the
loading panel is done.

Tabs:
  * Scan config - choose a scan mode. Starts on a blank choice that shows the
    app's name; Imaging sets the scan's size, step, exposure time and pattern, X / Y by hand, and sends the scan signal
    while recording it back and counting the photons of each pixel; G2 and Lifetime are still empty.
  * Instruments - choose an instrument (Waveform Generator, NikonTE2000,
    Time Tagger, Light Source) to connect and configure it. Light Source has
    its own select box of light sources: for now only the CoolLED pE-4000. With
    --debug, the Waveform Generator's analog outputs are set with the signal
    configuration (signal_tab.py), which also chooses the signal Imaging sends.
  * Wave Preview - shows the scan signals (wave_preview_tab.py); sends nothing.
  * Devices (only with --debug) - which instruments were found at start-up.

At the top right, beside the tabs, the theme switch (theme_switch.py)
chooses the look: System, Light or Dark.

Without the NI-DAQmx driver (DeviceSession checks it) the app still opens: the
waveform generator's controls, and Imaging's, are greyed out with a message
saying why (in debug mode the simulated device still works).

At start-up the app scans the PC's ports and connects the instruments it knows
(auto_loader.py), while the loading panel (loading_screen.py) shows it.
Without --debug, the result decides whether the selected scan is shown as
online or offline (SCAN_REQUIREMENTS in config.py).

Layout: app/gui/ui/main_window.ui.

Run from the project root:

    python -m app.gui.app [--debug]
"""

import traceback
from functools import partial

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QWidget

from app.config import SCAN_REQUIREMENTS
from app.gui.auto_loader import AutoLoader
from app.gui.coolled import CoolLEDPage
from app.gui.device_check import DeviceCheck, DevicesTab
from app.gui.imaging import ImagingPage
from app.gui.microscope import MicroscopeTab
from app.gui.miodaq import DeviceSession, WaveformGeneratorPage
from app.gui.qtbase import set_status
from app.gui.selector_tab import SelectorTab
from app.gui.signal_tab import SignalTab
from app.gui.theme_switch import ThemeSwitch
from app.gui.timetagger import TimeTaggerPage
from app.gui.title_page import TitlePage
from app.gui.ui.ui_main_window import Ui_MainWindow
from app.gui.wave_preview_tab import WavePreviewTab
from app.hardware.miodaq import MIODAQ


class App(QMainWindow):
    def __init__(self, debug=False):
        """
        Connects nothing by itself: loader.start() does.

        debug: show the signal configuration (in Instruments > Waveform
            Generator) and the Devices tab, and offer simulated instruments.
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

        self.tagger_page = TimeTaggerPage(simulated=debug)  # Imaging counts with its tagger
        self.imaging_page = ImagingPage(self.daq_session, self.tagger_page.session,
                                        get_signal=self.signal_tab.build_waveform,
                                        simulated=debug)
        self.title_page = TitlePage()
        self.scan_tab = SelectorTab("Mode")
        self.scan_tab.add_page("", self.title_page)  # blank choice, shown at start
        self.scan_tab.add_page("Imaging", self.imaging_page)
        self.scan_tab.add_page("G2", QWidget())  # no controls yet
        self.scan_tab.add_page("Lifetime", QWidget())  # no controls yet
        ui.tabs.addTab(self.scan_tab, "Scan config")

        self.generator_page = WaveformGeneratorPage(
            self.daq_session, simulated=debug,
            signal_tab=self.signal_tab if debug else None)
        self.scope_page = MicroscopeTab()
        self.instruments_tab = SelectorTab("Instrument")
        checked = {"NikonTE2000": self.scope_page, "Time Tagger": self.tagger_page}
        instruments = {"Waveform Generator": self.generator_page, **checked}
        # Light Source: a select box of the light sources the app can drive,
        # each with its own page. Add another one here, in light_sources.
        self.coolled_page = CoolLEDPage(simulated=debug)
        light_sources = {"CoolLED pE-4000": self.coolled_page}
        self.light_page = SelectorTab("Light source")
        for name, page in light_sources.items():
            self.light_page.add_page(name, page)
        checked.update(light_sources)
        # The generator is checked as the mioDAQ, the others by their name.
        self.device_check = DeviceCheck([MIODAQ, *checked], self)
        for name, page in {**instruments, "Light Source": self.light_page}.items():
            self.instruments_tab.add_page(name, page)
        for name, page in checked.items():
            page.checked.connect(partial(self.device_check.report, name))
        self.generator_page.checked.connect(partial(self.device_check.report, MIODAQ))
        self.loader = AutoLoader(self.device_check, {
            "Waveform Generator": self.generator_page.startup,
            **{name: page.startup for name, page in checked.items()}}, self)
        ui.tabs.addTab(self.instruments_tab, "Instruments")
        self.wave_tab = WavePreviewTab()
        ui.tabs.addTab(self.wave_tab, "Wave Preview")

        # A new scan size, step, exposure time or pattern on the Imaging page changes
        # the scan everywhere
        for load_scan in (self.signal_tab.load_scan, self.generator_page.outputs.load_scan,
                          self.wave_tab.load_scan):
            self.imaging_page.scan_panel.changed.connect(load_scan)
        # and a pattern chosen in the signal configuration is shown on the Imaging page
        self.signal_tab.pattern_group.buttonClicked.connect(
            lambda _button: self.imaging_page.scan_panel.show_pattern())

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
        self.loader.stop()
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
    """'Optics (NikonTE2000), Waveform Generator (mioDAQ)'"""
    return ", ".join(role if devices == [role] else f"{role} ({' or '.join(devices)})"
                     for role, devices in roles.items())


if __name__ == "__main__":
    from main import main
    main()
