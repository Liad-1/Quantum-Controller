"""
The raster scan's axes (app.waveforms.raster).
"""

import numpy as np
import pytest

from app import config
from app.waveforms.raster import ScanConfigError, generate_raster_waveform, get_scan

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
