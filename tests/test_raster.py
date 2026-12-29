"""
The scan waveform: its axes, patterns, padding and voltage check (app.waveforms.raster).
"""

import numpy as np
import pytest

from app import config
from app.hardware.miodaq import AO_LIMIT_V
from app.waveforms.raster import (ScanConfigError, check_scan_fits, generate_raster_waveform,
                                  get_scan)

SCAN = dict(scan_center=[0, 0], scan_size=[4, 2], step_size=[1, 1], scale=[10, 20])


@pytest.mark.parametrize("direction, fast", [("x", 0), ("y", 1)])
def test_each_axis_stays_on_its_own_output(direction, fast):
    waveform, _, _, n_fast, n_slow = generate_raster_waveform(
        **SCAN, raster_direction=direction)
    # X spans ±2 µm at 10 µm/V on ao0, Y spans ±1 µm at 20 µm/V on ao1
    np.testing.assert_allclose(waveform.min(axis=0), [-0.2, -0.05])
    np.testing.assert_allclose(waveform.max(axis=0), [0.2, 0.05])
    assert (n_fast, n_slow) == ((5, 3) if direction == "x" else (3, 5))
    line = waveform[:n_fast + 2]  # one line, with its two padding samples
    assert np.ptp(line[:, fast]) > 0 and np.ptp(line[:, 1 - fast]) == 0


@pytest.mark.parametrize("direction", ["X", "Y", "", None])
def test_unknown_direction_is_refused(monkeypatch, direction):
    monkeypatch.setattr(config, "RASTER_DIRECTION", direction)
    with pytest.raises(ScanConfigError, match="RASTER_DIRECTION"):  # app/app.py shows this one
        get_scan()


def lines(waveform, n_fast, n_slow):
    """The waveform as (line, sample in the line with its padding, output)."""
    return waveform.reshape(n_slow, n_fast + 2, 2)


@pytest.mark.parametrize("direction, fast_volts, slow_volts", [
    ("x", [-0.2, -0.1, 0, 0.1, 0.2], [-0.05, 0, 0.05]),
    ("y", [-0.05, 0, 0.05], [-0.2, -0.1, 0, 0.1, 0.2])])
@pytest.mark.parametrize("serpentine", [False, True])
def test_every_line(direction, fast_volts, slow_volts, serpentine):
    waveform, _, _, n_fast, n_slow = generate_raster_waveform(
        **SCAN, raster_direction=direction, serpentine=serpentine)
    fast = 0 if direction == "x" else 1
    # The first and last pixel are repeated: time for the mirror to settle
    forward = [fast_volts[0], *fast_volts, fast_volts[-1]]
    scan = lines(waveform, n_fast, n_slow)
    assert len(scan) == len(slow_volts)
    for i, (line, slow) in enumerate(zip(scan, slow_volts)):
        expected = forward[::-1] if serpentine and i % 2 else forward
        np.testing.assert_allclose(line[:, fast], expected, atol=1e-12)
        np.testing.assert_allclose(line[:, 1 - fast], slow, atol=1e-12)


def test_serpentine_never_jumps_back():
    raster, serpentine = (generate_raster_waveform(**SCAN, serpentine=s)[0] for s in (False, True))
    assert np.abs(np.diff(raster[:, 0])).max() == pytest.approx(0.4), "a whole line"
    assert np.abs(np.diff(serpentine[:, 0])).max() == pytest.approx(0.1), "one pixel"


@pytest.mark.parametrize("direction, fast, center_v, n_fast", [("x", 0, 0.2, 5), ("y", 1, 0.3, 3)])
def test_line_scan_is_one_line_through_the_center(direction, fast, center_v, n_fast):
    waveform, _, _, got_fast, n_slow = generate_raster_waveform(
        **{**SCAN, "scan_center": [3, 4]}, raster_direction=direction, scan_type="vector")
    assert (got_fast, n_slow) == (n_fast, 1) and waveform.shape == (n_fast + 2, 2)
    np.testing.assert_allclose(waveform[:, 1 - fast], center_v)
    assert np.ptp(waveform[:, fast]) > 0


def test_coordinates_are_the_pixels_in_um():
    waveform, x, y, n_fast, n_slow = generate_raster_waveform(**{**SCAN, "scan_center": [3, -4]})
    np.testing.assert_allclose(x, [1, 2, 3, 4, 5])
    np.testing.assert_allclose(y, [-5, -4, -3])
    pixels = lines(waveform, n_fast, n_slow)[:, 1:-1] * SCAN["scale"]  # V to um
    np.testing.assert_allclose(pixels[0, :, 0], x)
    np.testing.assert_allclose(pixels[:, 0, 1], y)


@pytest.mark.parametrize("sign", [1, -1])
def test_scan_up_to_the_output_limit_fits(sign):
    check_scan_fits(np.array([[0, 0], [sign * AO_LIMIT_V, sign * AO_LIMIT_V]]), scale=[10, 20])


@pytest.mark.parametrize("volts, named, fine", [
    ([9.6, 0], "X needs", "Y needs"), ([0, -9.6], "Y needs", "X needs")])
def test_scan_beyond_the_output_limit_names_the_axis(volts, named, fine):
    with pytest.raises(ScanConfigError) as refused:
        check_scan_fits(np.array([[0, 0], volts]), scale=[10, 20])
    assert named in str(refused.value) and fine not in str(refused.value)


def test_both_axes_beyond_the_limit_are_reported():
    with pytest.raises(ScanConfigError, match=r"(?s)X can reach ±95 µm.*Y can reach ±190 µm"):
        check_scan_fits(np.array([[0, 0], [10, 10]]), scale=[10, 20])


@pytest.fixture
def scan_config(monkeypatch):
    values = dict(SCAN_CENTER=[0, 0], SCAN_SIZE=[4, 2], STEP_SIZE=[1, 1], SCALE=[10, 20],
                  RASTER_DIRECTION="x", SCAN_PATTERN="serpentine", SCAN_TYPE="matrix")
    for name, value in values.items():
        monkeypatch.setattr(config, name, value)


def test_get_scan_uses_the_settings(scan_config):
    raster, serpentine = (generate_raster_waveform(**SCAN, serpentine=s)[0] for s in (False, True))
    np.testing.assert_array_equal(get_scan()[0], serpentine)
    np.testing.assert_array_equal(get_scan("raster")[0], raster)


def test_a_scan_that_does_not_fit_is_made_but_refused_by_the_check(scan_config, monkeypatch):
    monkeypatch.setattr(config, "SCAN_CENTER", [94, 0])  # X up to 96 um = 9.6 V
    waveform = get_scan()[0]
    with pytest.raises(ScanConfigError, match="X needs"):
        check_scan_fits(waveform)
