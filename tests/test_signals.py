"""
The signal shapes sent to the outputs (app.waveforms.signals).
"""

import numpy as np
import pytest

from app.waveforms.signals import (COSINE, DC, RASTER, RASTER_X, RASTER_Y, SAWTOOTH, SCAN_X,
                                   SCAN_Y, SERPENTINE, SERPENTINE_X, SERPENTINE_Y, SINE, SQUARE,
                                   TRIANGLE, WAVES, ZERO, closest_option, loop_samples,
                                   make_signal, make_wave, signal_options)

SCANS = {RASTER: np.array([[1, 2], [3, 4], [5, 6]]),
         SERPENTINE: np.array([[10, 20], [30, 40], [50, 60]])}


@pytest.mark.parametrize("name, at_eighths", [
    # One period, in eighths, of amplitude 1
    (SINE, [0, 0.5 ** 0.5, 1, 0.5 ** 0.5, 0, -0.5 ** 0.5, -1, -0.5 ** 0.5]),
    (COSINE, [1, 0.5 ** 0.5, 0, -0.5 ** 0.5, -1, -0.5 ** 0.5, 0, 0.5 ** 0.5]),
    (TRIANGLE, [-1, -0.5, 0, 0.5, 1, 0.5, 0, -0.5]),
    (SAWTOOTH, [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75]),
    (SQUARE, [1, 1, 1, 1, -1, -1, -1, -1])])
def test_shape_amplitude_frequency_and_offset(name, at_eighths):
    # 5 Hz at 40 samples/s: 8 samples per period, 2 periods
    wave = make_wave(name, 16, 40, amplitude=2, frequency=5, offset=0.5)
    np.testing.assert_allclose(wave, 0.5 + 2 * np.tile(at_eighths, 2), atol=1e-9)


def test_constant_signals():
    np.testing.assert_array_equal(make_wave(DC, 3, 10, amplitude=2, offset=0.7), [0.7] * 3)
    np.testing.assert_array_equal(make_wave(ZERO, 3, 10, amplitude=2, offset=0.7), [0] * 3)


def test_unknown_signal_is_refused():
    with pytest.raises(ValueError, match="Unknown signal: Noise"):
        make_wave("Noise", 3, 10)


@pytest.mark.parametrize("name, pattern, expected", [
    (SCAN_X, RASTER, [1, 3, 5]), (SCAN_Y, RASTER, [2, 4, 6]),
    (SCAN_X, SERPENTINE, [10, 30, 50]), (SCAN_Y, SERPENTINE, [20, 40, 60]),
    # These have a pattern of their own, whatever the global one is
    (RASTER_X, SERPENTINE, [1, 3, 5]), (RASTER_Y, SERPENTINE, [2, 4, 6]),
    (SERPENTINE_X, RASTER, [10, 30, 50]), (SERPENTINE_Y, RASTER, [20, 40, 60])])
def test_scan_signals_take_their_axis_and_pattern(name, pattern, expected):
    np.testing.assert_array_equal(make_signal(name, SCANS, 400, pattern), expected)


def test_changing_a_scan_signal_leaves_the_scan_alone():
    make_signal(SCAN_X, SCANS, 400)[:] = 0
    np.testing.assert_array_equal(SCANS[RASTER][:, 0], [1, 3, 5])


@pytest.mark.parametrize("name", WAVES)
def test_waves_are_as_long_as_the_scan(name):
    signal = make_signal(name, SCANS, 400, amplitude=1, frequency=50, offset=0.2)
    np.testing.assert_array_equal(signal, make_wave(name, 3, 400, 1, 50, 0.2))


def test_only_the_fast_axis_offers_both_patterns():
    assert signal_options("x") == [RASTER_X, SERPENTINE_X, SCAN_Y, *WAVES]
    assert signal_options("y") == [SCAN_X, RASTER_Y, SERPENTINE_Y, *WAVES]


@pytest.mark.parametrize("name, fast_axis, pattern, expected", [
    (SINE, "x", RASTER, SINE), (SCAN_Y, "x", RASTER, SCAN_Y),  # still offered
    (SCAN_X, "x", RASTER, RASTER_X), (SCAN_X, "x", SERPENTINE, SERPENTINE_X),
    (SCAN_Y, "y", SERPENTINE, SERPENTINE_Y),
    (SERPENTINE_Y, "x", SERPENTINE, SCAN_Y)])  # the slow axis has only one
def test_closest_option_stays_on_the_same_axis(name, fast_axis, pattern, expected):
    assert closest_option(name, signal_options(fast_axis), pattern) == expected


@pytest.mark.parametrize("frequencies, samples", [
    ([10], 100),        # one period is long enough
    ([50], 100),        # 5 periods, to last min_s
    ([4, 6], 500),      # both fit in 0.5 s
    ([0.5], 2000),
    ([], 100)])
def test_repeated_buffer_holds_whole_periods(frequencies, samples):
    assert loop_samples(frequencies, 1000) == (samples, True)


def test_repeated_buffer_has_no_jump():
    n, seamless = loop_samples([3, 7], 1000)
    wave = make_wave(SINE, 2 * n, 1000, 1, 3) + make_wave(SINE, 2 * n, 1000, 1, 7)
    assert seamless
    np.testing.assert_allclose(wave[:n], wave[n:], atol=1e-9)


def test_no_seamless_buffer_gives_the_longest_one():
    assert loop_samples([0.01], 1000) == (10_000, False)  # a period takes 100 s


@pytest.mark.parametrize("frequency", [0, -1, float("nan")])
def test_impossible_frequency_is_refused(frequency):
    with pytest.raises(ValueError, match="above 0 Hz"):
        loop_samples([frequency], 1000)
