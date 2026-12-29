"""
PhotonPanel: the photon image of an Imaging run, counted by the Time Tagger
connected in Instruments > Time Tagger.

One of its inputs gets the photon detector, another the pulse that the mioDAQ
sends at every step of the scan (STEP_PULSE_LINE). Both are chosen here and
remembered in settings.toml (PHOTON_CHANNEL, PULSE_CHANNEL); with the photon
channel Off, or no Time Tagger, a run works as before, without an image.

LoopbackPanel calls start() before it sends the scan, update() while it runs to
read the counts, show_until() to put those that the green point has reached in
`image` (counts per pixel, nan where there are none yet), and finish() at its end,
which adds the rest.
Pulses that do not fit the scan (missed, or extra ones) give a red message, as
the counts are then in the wrong pixels.
Layout: app/gui/ui/photon_panel.ui.
"""

import numpy as np
from PySide6.QtWidgets import QGroupBox

from app import config
from app.gui.qtbase import set_status, show_error
from app.gui.timetagger.session import set_pulse_trigger
from app.gui.ui.ui_photon_panel import Ui_PhotonPanel
from app.hardware.miodaq import find_steps
from app.settings import save_setting
from app.waveforms.raster import pixel_indices

OFF = "Off"


class PhotonPanel(QGroupBox):
    def __init__(self, session, daq_session, parent=None):
        """session: the TaggerSession of the Time Tagger page; daq_session: the
        DeviceSession, busy while a scan runs."""
        super().__init__(parent)
        self.ui = ui = Ui_PhotonPanel()
        ui.setupUi(self)
        self.session, self.daq_session = session, daq_session
        self.image = None      # counts per pixel (y, x) of the last run
        self.counting = False  # between start() and finish()
        self._device = None    # the tagger whose channels are listed
        ui.photonChannel.activated.connect(
            lambda _index: self._save("PHOTON_CHANNEL", self.photon_channel()))
        ui.pulseChannel.activated.connect(lambda _index: self._set_pulse_channel())
        session.subscribe(self._update)
        session.closing.connect(self._tagger_closing)
        daq_session.subscribe(self._update)
        self._update()
        self._show_ready()

    # --- channels -------------------------------------------------------------
    def photon_channel(self):
        """The Time Tagger input of the detector; 0 = Off."""
        text = self.ui.photonChannel.currentText()
        return 0 if text in ("", OFF) else int(text)

    def pulse_channel(self):
        return int(self.ui.pulseChannel.currentText() or 0)

    def _set_pulse_channel(self):
        self._save("PULSE_CHANNEL", self.pulse_channel())
        try:
            set_pulse_trigger(self.session.device)
        except Exception as err:
            show_error("Time Tagger error", err, self)

    def _save(self, name, channel):
        setattr(config, name, channel)
        self._show_ready()
        try:
            save_setting(name, channel)
        except (OSError, ValueError) as err:
            set_status(self.ui.photonStatus,
                       f"In use, but not saved for the next start: {err}", warn=True)

    def _update(self):
        device = self.session.device
        self.setEnabled(device is not None and not self.daq_session.busy)
        if device is self._device:
            return
        self._device = device
        ui = self.ui
        ui.photonChannel.clear()
        ui.pulseChannel.clear()
        if device is not None:
            channels = [str(c) for c in device.channels]
            ui.photonChannel.addItems([OFF, *channels])
            ui.pulseChannel.addItems(channels)
            for combo, channel in ((ui.photonChannel, config.PHOTON_CHANNEL),
                                   (ui.pulseChannel, config.PULSE_CHANNEL)):
                combo.setCurrentIndex(max(0, combo.findText(str(channel))))
        self._show_ready()

    def _show_ready(self):
        if self._device is None:
            text = "Connect a Time Tagger in Instruments > Time Tagger to get an image."
        elif not self.photon_channel():
            text = "Off: a run gives no image."
        else:
            text = "Run counts the photons of each pixel."
        set_status(self.ui.photonStatus, text)

    # --- a run ----------------------------------------------------------------
    def wanted(self):
        """Whether a run should count photons."""
        return self.session.device is not None and self.photon_channel() > 0

    def start(self, waveform, rate, grid_um):
        """Get the Time Tagger ready for the scan `waveform` (N, 2) at `rate`, on
        the pixels at grid_um (x, y). Raises ValueError if the channels are wrong."""
        photon, pulse = self.photon_channel(), self.pulse_channel()
        if photon == pulse:
            raise ValueError("The photon channel and the pulse channel must differ.")
        steps = np.flatnonzero(find_steps(waveform))
        self._pixels = pixel_indices(waveform[steps], *grid_um)
        self._starts_s = (steps - steps[0]) / rate
        self._exposure_s = 1 / rate
        self.session.device.start_pixels(photon, pulse, self._starts_s, self._exposure_s)
        self.image = np.full([len(axis) for axis in reversed(grid_um)], np.nan)
        self._done = self._shown = 0  # pixels counted, and those of them in the image
        self._counts = np.zeros(len(steps))
        self.counting = True
        self.session.set_imaging(True)
        set_status(self.ui.photonStatus, "Waiting for the first pulse…")

    def update(self, last=False):
        """Read the counts so far (last: the scan has ended)."""
        if not self.counting:
            return
        try:
            counts, done = self.session.device.pixels(last)
        except Exception as err:
            self._end()
            set_status(self.ui.photonStatus, f"Counting stopped: {err}", warn=True)
            return
        if done != self._done:
            self._counts, self._done = counts, done
            set_status(self.ui.photonStatus,
                       f"{done:,} of {len(self._starts_s):,} pixels counted")

    def show_until(self, t_s):
        """Put the counted pixels that the scan reaches up to t_s (seconds after its
        start) in the image. Returns whether there are new ones."""
        if self.image is None:
            return False
        end = min(self._done, int(np.searchsorted(self._starts_s, t_s, side="right")))
        if end <= self._shown:
            return False
        new = slice(self._shown, end)
        rows, columns = self._pixels
        self.image[rows[new], columns[new]] = self._counts[new]
        self._shown = end
        return True

    def finish(self, complete):
        """The run has ended; complete: the whole scan was sent."""
        if not self.counting:
            return
        self.update(last=True)
        self.show_until(np.inf)
        if not self.counting:  # reading failed: the message says so
            return
        done, expected = self._done, len(self._starts_s)
        try:
            problem = self._pulse_problem() if complete else ""
        except Exception as err:
            problem = f"The pulses could not be checked: {err}"
        self._end()
        if done == 0:
            self.image = None  # nothing to show: keep the grid
        if problem:
            set_status(self.ui.photonStatus, problem, warn=True)
        elif not complete:
            set_status(self.ui.photonStatus, f"Stopped after {done:,} of {expected:,} pixels.")
        else:
            set_status(self.ui.photonStatus,
                       f"{done:,} pixels, {np.nanmin(self.image):,.0f} to "
                       f"{np.nanmax(self.image):,.0f} counts per pixel.", ok=True)

    def _pulse_problem(self):
        """What is wrong with the pulses of a whole scan, or ""."""
        done, expected = self._done, len(self._starts_s)
        if done == 0:
            return (f"No pulses on channel {self.pulse_channel()}. Check the wire from "
                    f"{config.STEP_PULSE_LINE}, the channel, and its trigger level "
                    "(Instruments > Time Tagger).")
        if done < expected:
            return (f"Only {done:,} of {expected:,} pulses were seen, so the image is "
                    "shifted. Check the pulse's trigger level and wire.")
        gaps, right = np.diff(self.session.device.pixel_times()), np.diff(self._starts_s)
        wrong = np.flatnonzero(np.abs(gaps - right) > self._exposure_s / 2)
        if len(wrong):
            i = wrong[0]
            return (f"The pulses do not fit the scan: {len(wrong):,} wrong gaps, the first "
                    f"after pixel {i + 1:,} ({gaps[i] * 1000:.3g} ms, not "
                    f"{right[i] * 1000:.3g} ms). The image is shifted. Check the pulse's "
                    "trigger level and wire.")
        return ""

    def _end(self):
        self.counting = False
        try:
            if self.session.device is not None:
                self.session.device.stop_pixels()
        except Exception as err:
            show_error("Time Tagger error", err, self)
        self.session.set_imaging(False)

    def _tagger_closing(self):
        if self.counting:
            self._end()

    def clear(self):
        """Forget the image: the scan has changed."""
        self.image = None
