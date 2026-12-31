"""
The Wave Preview tab: its list, the plotted signal and following the scan settings.
"""

import numpy as np
import pytest

from app import config
from app.gui.app import App
from app.gui.startup import make_application
from app.gui.wave_preview_tab import WavePreviewTab
from app.waveforms.raster import get_scan


@pytest.fixture
def make_tab(qtbot):
    def make():
        make_application()
        w = WavePreviewTab()
        qtbot.addWidget(w)
        w.resize(1000, 700)
        w.show()
        return w
    return make


def _names(tab):
    return [tab.ui.waves.item(i).text() for i in range(tab.ui.waves.count())]


def _volts(tab):
    return tab.figure.axes[0].lines[0].get_ydata()[:-1]  # the last sample is drawn twice


def test_first_signal_is_drawn_in_a_square(make_tab):
    tab = make_tab()
    assert _names(tab) == ["Raster scan X", "Scan Y", "Serpentine scan X"]
    assert tab.ui.waves.currentRow() == 0
    tab.canvas.draw()
    box = tab.figure.axes[0].get_window_extent()
    assert box.width == pytest.approx(box.height, abs=1)


@pytest.mark.parametrize("direction, row, pattern, column", [
    ("x", 0, "raster", 0), ("x", 1, "raster", 1), ("x", 2, "serpentine", 0),
    ("y", 0, "raster", 1), ("y", 1, "raster", 0), ("y", 2, "serpentine", 1)])
def test_shows_five_lines_of_the_chosen_signal(make_tab, monkeypatch, direction, row,
                                               pattern, column):
    monkeypatch.setattr(config, "RASTER_DIRECTION", direction)
    tab = make_tab()
    tab.ui.waves.setCurrentRow(row)
    scan, _, _, n_fast, _ = get_scan(pattern)
    np.testing.assert_array_equal(_volts(tab), scan[:5 * (n_fast + 2), column])
    assert tab.figure.axes[0].get_title().startswith(tab.ui.waves.currentItem().text())


def test_one_line_scan(make_tab, monkeypatch):
    monkeypatch.setattr(config, "SCAN_TYPE", "vector")
    tab = make_tab()
    np.testing.assert_array_equal(_volts(tab), get_scan("raster")[0][:, 0])


def test_warns_over_the_output_limit(make_tab, monkeypatch):
    tab = make_tab()
    assert tab.ui.status.property("status") == "muted"
    monkeypatch.setattr(config, "SCAN_CENTER", [1000, 0])
    tab.load_scan()
    assert "WARNING" in tab.ui.status.text() and tab.ui.status.property("status") == "warn"


def test_follows_the_imaging_page_once_shown(qtbot):
    make_application()
    window = App()
    qtbot.addWidget(window)
    window.show()
    tab, panel = window.wave_tab, window.imaging_page.scan_panel
    window.ui.tabs.setCurrentWidget(tab)
    before = _volts(tab)
    window.ui.tabs.setCurrentWidget(window.scan_tab)
    for entry, value in zip([*panel.size_entries, *panel.step_entries], (4, 4, 1, 1)):
        entry.setText(str(value))
    panel.apply()
    assert config.SCAN_SIZE == [4, 4]
    np.testing.assert_array_equal(_volts(tab), before)  # hidden: not drawn
    window.ui.tabs.setCurrentWidget(tab)
    np.testing.assert_array_equal(_volts(tab), get_scan("raster")[0][:, 0])
    window.close()
