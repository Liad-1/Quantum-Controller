"""
Outputs: the channels of the connected waveform generator, on its page.

* Analog outputs - a ChannelPanel (wave and its parameters) per channel, and
  Start / Stop output, which plays all of them continuously at GENERATOR_RATE.
  A channel can also send a raster or serpentine scan (X or Y, as set in
  config.py or on the Imaging page); then all of them play at the scan's scan_rate(), the scan's
  length repeated, as Imaging sends it.
  In debug mode the signal configuration (SignalTab: scan pattern, manual
  channels with raster / serpentine scans, test plot) takes the channels'
  place, and its signal, the one Imaging sends, is played at scan_rate().
  While they play the session is busy, so Imaging and the device selection
  are locked, and so are the channels' settings.
* Digital lines - LOW / HIGH per line, applied at once. A line is driven only
  once set; it starts blank ("not set"). An Imaging run pulses STEP_PULSE_LINE,
  so that one is locked meanwhile, and is LOW afterwards.

The widgets live in the page's layout (app/gui/ui/waveform_generator_page.ui);
they are rebuilt for each device connected.
"""

import numpy as np
from PySide6.QtWidgets import QComboBox, QLabel

from app.config import GENERATOR_RATE, STEP_PULSE_LINE
from app.gui.channel_panel import ChannelPanel
from app.gui.qtbase import set_status, show_error
from app.waveforms.raster import get_scan, scan_rate
from app.waveforms.signals import (PATTERNS, RASTER, RASTER_X, RASTER_Y, SCAN_SIGNALS,
                                   SERPENTINE_X, SERPENTINE_Y, USES_PARAMS, WAVES, ZERO,
                                   loop_samples, make_signal, make_wave)

LEVELS = ["LOW", "HIGH"]
SIGNALS = [RASTER_X, SERPENTINE_X, RASTER_Y, SERPENTINE_Y, *WAVES]


class Outputs:
    def __init__(self, session, ui, parent, signal_tab=None):
        """
        ui: the page's Ui_WaveformGeneratorPage; parent: for error boxes.
        signal_tab: a SignalTab to configure ao0 / ao1 with (debug mode),
            instead of a ChannelPanel per analog output.
        """
        self.session = session
        self.ui = ui
        self.parent = parent
        self.signal_tab = signal_tab
        if signal_tab is not None:
            ui.analogChannels.addWidget(signal_tab)
        self.panels = []  # ChannelPanel per analog output (none with signal_tab)
        self.levels = {}  # line: its LOW / HIGH box
        self._scans = None  # {pattern: scan (N, 2)}, made when first needed
        self._device = None  # the device whose channels are shown
        ui.startButton.clicked.connect(self._toggle)
        session.subscribe(self._update)
        self._update()

    @property
    def playing(self):
        device = self.session.device
        return device is not None and device.outputting

    # --- channels of the device ----------------------------------------------
    def _rebuild(self, device):
        for panel in self.panels:
            panel.deleteLater()
        self.panels = []
        grid = self.ui.digitalGrid
        while grid.count():
            grid.takeAt(0).widget().deleteLater()
        self.levels = {}
        if device is None:
            return
        for channel in device.ao_channels if self.signal_tab is None else []:
            panel = ChannelPanel(channel, ZERO, SIGNALS)
            self.ui.analogChannels.addWidget(panel)
            self.panels.append(panel)
        rows = -(-len(device.do_lines) // 2)  # two columns of lines
        for i, line in enumerate(device.do_lines):
            box = QComboBox()
            box.addItems(LEVELS)
            box.setPlaceholderText("not set")
            box.setCurrentIndex(-1)
            box.activated.connect(lambda index, line=line: self._set_line(line, index))
            row, column = i % rows, 2 * (i // rows)
            grid.addWidget(QLabel(line), row, column)
            grid.addWidget(box, row, column + 1)
            self.levels[line] = box

    def _update(self):
        s, ui = self.session, self.ui
        if s.device is not self._device:
            self._device = s.device
            self._rebuild(s.device)
            if s.device is None:
                set_status(ui.outputStatus, "Connect a device to see its channels.")
            else:
                set_status(ui.outputStatus, "Not playing")
        playing = self.playing
        ui.analogBox.setEnabled(s.connected)
        ui.digitalBox.setEnabled(s.connected)
        for panel in self.panels:
            panel.set_enabled(not s.busy)
        if self.signal_tab is not None:
            self.signal_tab.set_locked(s.busy)
        imaging = s.busy and not playing  # Imaging is using the device
        ui.startButton.setEnabled(s.connected and not imaging)
        ui.startButton.setText("Stop output" if playing else "Start output")
        if STEP_PULSE_LINE in self.levels:
            box = self.levels[STEP_PULSE_LINE]
            box.setEnabled(not imaging)
            self._show_level(STEP_PULSE_LINE)  # a run has left it LOW

    def load_scan(self):
        """The scan has changed: make it again when next needed."""
        self._scans = None

    # --- analog outputs -------------------------------------------------------
    def _toggle(self):
        if self.playing:
            self.stop()
        else:
            self.start()

    def build(self):
        """(waveform (N, channels), rate, names, seamless) of the channels'
        waves; seamless None: not known (the signal configuration's waveform).
        Raises ValueError on invalid parameters."""
        if self.signal_tab is not None:
            waveform, ao0, ao1 = self.signal_tab.build_waveform()
            return waveform, scan_rate(), [f"ao0 {ao0}", f"ao1 {ao1}"], None
        waves = [(panel.signal(), panel.params()) for panel in self.panels]
        scan = any(name in SCAN_SIGNALS for name, _ in waves)
        rate = scan_rate() if scan else GENERATOR_RATE
        frequencies = []
        for panel, (name, params) in zip(self.panels, waves):
            if "frequency" not in USES_PARAMS[name]:
                continue
            f = params["frequency"]
            if not 0 < f <= rate / 2:
                with_scan = " with a scan" if scan else ""
                raise ValueError(f"{panel.title()}: the frequency must be above 0 and "
                                 f"at most {rate / 2:g} Hz (half of {rate:g} samples/s"
                                 f"{with_scan}).")
            frequencies.append(f)
        names = [f"{panel.title()} {panel.signal()}" for panel in self.panels]
        if scan:  # the scan's samples and timing, as Imaging sends it
            if self._scans is None:
                self._scans = {pattern: get_scan(pattern)[0] for pattern in PATTERNS}
            data = np.column_stack([make_signal(name, self._scans, rate, RASTER, **params)
                                    for name, params in waves])
            return data, rate, names, None
        n, seamless = loop_samples(frequencies, rate)
        data = np.column_stack([make_wave(name, n, rate, **params) for name, params in waves])
        return data, rate, names, seamless

    def start(self):
        device = self.session.device
        try:
            data, rate, names, seamless = self.build()
            device.start_output(data, rate)
        except ValueError as err:  # bad parameters, or above the output limit
            show_error("Invalid input", err, self.parent)
            return
        except Exception as err:
            show_error("Waveform generator error", err, self.parent)
            self.session.check(err)
            return
        text = (f"Playing: {', '.join(names)}. {rate:,g} samples/s, the same "
                f"{len(data) / rate:g} s repeated.")
        if seamless is False:
            text += (" The frequencies do not fit a whole number of periods in it, so "
                     "the waves jump once per repeat.")
        set_status(self.ui.outputStatus, text, ok=seamless is not False,
                   warn=seamless is False)
        self.session.set_busy(True)

    def stop(self):
        """Stop the output (back to 0 V); does nothing if not playing."""
        if not self.playing:
            return
        error = None
        try:
            self.session.device.stop_output()
        except Exception as err:
            error = err
        self.session.set_busy(False)
        set_status(self.ui.outputStatus, "Not playing")
        if error is not None:
            show_error("Waveform generator error", error, self.parent)
            self.session.check(error)

    # --- digital lines --------------------------------------------------------
    def _show_level(self, line):
        """Show the level the line really has."""
        state = self.session.device.do_states.get(line)
        self.levels[line].setCurrentIndex(-1 if state is None else int(state))

    def _set_line(self, line, index):
        device = self.session.device
        try:
            device.set_do(line, index == 1)
        except Exception as err:
            self._show_level(line)
            show_error("Waveform generator error", err, self.parent)
            self.session.check(err)
