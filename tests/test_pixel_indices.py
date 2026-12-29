"""Which pixel of the image each pulse of a scan belongs to."""

import numpy as np
import pytest

from app import config
from app.hardware.miodaq import find_steps
from app.waveforms.raster import get_scan, pixel_indices


def visit_order(monkeypatch, **settings):
    base = {"SCAN_SIZE": [2.0, 1.0], "STEP_SIZE": [1.0, 1.0], "SCAN_TYPE": "matrix",
            "RASTER_DIRECTION": "x", **settings}
    for name, value in base.items():
        monkeypatch.setattr(config, name, value)
    waveform, x_um, y_um, _, _ = get_scan(base.get("SCAN_PATTERN"))
    rows, columns = pixel_indices(waveform[find_steps(waveform)], x_um, y_um)
    return list(zip(rows.tolist(), columns.tolist()))


@pytest.mark.parametrize("pattern, direction, expected", [
    ("raster", "x", [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)]),
    ("serpentine", "x", [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0)]),
    ("raster", "y", [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2)]),
    ("serpentine", "y", [(0, 0), (1, 0), (1, 1), (0, 1), (0, 2), (1, 2)])])
def test_order_of_the_pixels(monkeypatch, pattern, direction, expected):
    assert visit_order(monkeypatch, SCAN_PATTERN=pattern, RASTER_DIRECTION=direction) == expected


@pytest.mark.parametrize("pattern", ["raster", "serpentine"])
def test_every_pixel_of_the_default_scan_once(monkeypatch, pattern):
    order = visit_order(monkeypatch, SCAN_PATTERN=pattern, SCAN_SIZE=[10.0, 10.0],
                        STEP_SIZE=[0.2, 0.2])
    assert len(order) == len(set(order)) == 51 * 51


def test_line_scan_stays_on_one_row(monkeypatch):
    order = visit_order(monkeypatch, SCAN_TYPE="vector", SCAN_SIZE=[4.0, 4.0])
    assert order == [(2, column) for column in range(5)]


def test_an_axis_of_one_pixel():
    rows, columns = pixel_indices(np.zeros((1, 2)), np.array([0.0]), np.array([0.0]))
    assert (rows[0], columns[0]) == (0, 0)
