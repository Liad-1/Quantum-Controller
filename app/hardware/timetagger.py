"""
Swabian Time Tagger, with a simulated one for use without hardware.

    tagger = open_tagger(list_taggers()[0])
    tagger.set_trigger_level(1, 0.5)
    tagger.start_counts([1, 2], binwidth_ms=10, window_s=10)
    t, rates = tagger.counts()     # seconds (0 = now), counts/s: a row per channel
    tagger.close()

If the Swabian library is missing the app still runs: only connecting to a
real tagger fails, with an error that says how to install it.
"""

import time

import numpy as np

from app.settings import INSTALLED

try:
    from Swabian import TimeTagger
    _import_error = None
except ImportError as err:
    TimeTagger, _import_error = None, err

SIMULATED = "Simulated Time Tagger"
PS_PER_S = 1e12
PS_PER_MS = 1e9
MAX_BINS = 100_000  # keeps the live plot responsive


def _library():
    """The Swabian TimeTagger module; raises if it could not be imported."""
    if TimeTagger is None:
        if INSTALLED:  # it comes with the app, so pip would not help
            raise RuntimeError(
                f"The Time Tagger library could not be loaded: {_import_error}"
            ) from _import_error
        raise RuntimeError(
            "The Time Tagger library is not installed. Install the Swabian Time Tagger "
            "software, then: pip install Swabian-TimeTagger "
            '(not "timetagger", an unrelated app).') from _import_error
    return TimeTagger


def list_taggers():
    """Serials of the connected Time Taggers. Raises if the library is missing."""
    return list(_library().scanTimeTagger())


def open_tagger(serial):
    return SimulatedTagger() if serial == SIMULATED else TimeTaggerDevice(serial)


def _bins(binwidth_ms, window_s):
    """Number of bins in the window; raises ValueError if it makes no sense."""
    if not (np.isfinite(binwidth_ms) and np.isfinite(window_s)
            and binwidth_ms > 0 and window_s > 0):
        raise ValueError("Bin width and time window must be positive numbers.")
    bins = round(window_s * 1e3 / binwidth_ms)
    if not 2 <= bins <= MAX_BINS:
        raise ValueError(f"The time window must hold 2 to {MAX_BINS} bins, not {bins}.")
    return bins


def _check_trigger(volts, lo, hi):
    if not lo <= volts <= hi:
        raise ValueError(f"The trigger level must be {lo:g} to {hi:g} V, not {volts:g} V.")


class TimeTaggerDevice:
    def __init__(self, serial):
        self._lib = _library()
        self._tagger = self._lib.createTimeTagger(serial)
        self._counter = None
        self._test_channels = set()  # test signals turned on here
        try:
            self.model = self._tagger.getModel()
            self.serial = self._tagger.getSerial()
            # Negative numbers are the falling edges of the same inputs
            self.channels = [c for c in self._tagger.getChannelList() if c > 0]
        except Exception:
            self.close()
            raise

    def trigger_level(self, channel):
        return self._tagger.getTriggerLevel(channel)

    def set_trigger_level(self, channel, volts):
        _check_trigger(volts, *self._tagger.getTriggerLevelRange(channel))
        self._tagger.setTriggerLevel(channel, volts)

    def test_signal(self, channel):
        return self._tagger.getTestSignal(channel)

    def set_test_signal(self, channel, on):
        self._tagger.setTestSignal(channel, on)
        if on:
            self._test_channels.add(channel)
        else:
            self._test_channels.discard(channel)

    def start_counts(self, channels, binwidth_ms, window_s):
        bins = _bins(binwidth_ms, window_s)
        self.stop_counts()
        self._binwidth_ps = round(binwidth_ms * PS_PER_MS)
        self._counter = self._lib.Counter(self._tagger, channels=list(channels),
                                          binwidth=self._binwidth_ps, n_values=bins)

    def counts(self):
        """(time in s with 0 = now, count rates in counts/s: a row per channel)"""
        counter = self._counter
        if counter is None:
            raise RuntimeError("Not counting: call start_counts first.")
        t = counter.getIndex() / PS_PER_S
        return t - t[-1], counter.getData() / (self._binwidth_ps / PS_PER_S)

    def stop_counts(self):
        counter, self._counter = self._counter, None
        if counter is not None:
            counter.stop()

    def close(self):
        """Stop counting, turn off our test signals and free the tagger."""
        try:
            self.stop_counts()
            for channel in list(self._test_channels):
                self.set_test_signal(channel, False)
        finally:
            self._lib.freeTimeTagger(self._tagger)


class SimulatedTagger:
    """Random counts: a low rate, or a high one with the test signal on."""

    RATE, TEST_RATE = 10_000, 800_000  # counts/s
    TRIGGER_RANGE = (-2.5, 2.5)

    def __init__(self):
        self.model, self.serial = "Simulated Time Tagger", SIMULATED
        self.channels = list(range(1, 9))
        self._levels = dict.fromkeys(self.channels, 0.5)
        self._test_channels = set()
        self._channels = []  # being counted
        self._rng = np.random.default_rng()

    def trigger_level(self, channel):
        return self._levels[channel]

    def set_trigger_level(self, channel, volts):
        _check_trigger(volts, *self.TRIGGER_RANGE)
        self._levels[channel] = volts

    def test_signal(self, channel):
        return channel in self._test_channels

    def set_test_signal(self, channel, on):
        if on:
            self._test_channels.add(channel)
        else:
            self._test_channels.discard(channel)

    def start_counts(self, channels, binwidth_ms, window_s):
        self._counts = np.zeros((len(channels), _bins(binwidth_ms, window_s)))
        self._binwidth_s = binwidth_ms / 1e3
        self._channels = list(channels)
        self._t_start, self._filled = time.monotonic(), 0

    def counts(self):
        done = int((time.monotonic() - self._t_start) / self._binwidth_s)
        bins = self._counts.shape[1]
        n = min(done - self._filled, bins)  # bins since the last call
        self._filled = done
        if n:
            rates = [self.TEST_RATE if self.test_signal(c) else self.RATE
                     for c in self._channels]
            new = [self._rng.poisson(rate * self._binwidth_s, n) for rate in rates]
            self._counts = np.concatenate([self._counts[:, n:], new], axis=1)
        t = np.arange(1 - bins, 1) * self._binwidth_s
        return t, self._counts / self._binwidth_s

    def stop_counts(self):
        self._channels = []

    def close(self):
        self.stop_counts()
        self._test_channels.clear()
