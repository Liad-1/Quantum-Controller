"""
The signal configuration (shown with --debug in Instruments > Waveform Generator).
"""

import pytest
from PySide6.QtCore import Qt

from app.waveforms.raster import scan_rate
from app.gui.signal_tab import SignalTab
from app.gui.startup import make_application
from app.waveforms.signals import SCAN_X, SCAN_Y, USES_PARAMS


@pytest.fixture
def tab(qtbot):
    make_application()
    w = SignalTab()
    qtbot.addWidget(w)
    # Offscreen, an unsized window leaves the plot ~85 px wide, too narrow
    # for tight_layout (it warns on every redraw).
    w.resize(1000, 700)
    w.show()
    return w


def _titles(tab):
    return [ax.get_title() for ax in tab.figure.axes]


def _radio(group, value):
    return next(b for b in group.buttons() if b.property("value") == value)


def test_starts_locked_on_scan_signals_and_plots(tab):
    assert tab.ao0.signal() == SCAN_X
    assert tab.ao1.signal() == SCAN_Y
    assert not tab.ao0.isEnabled()
    assert tab.figure.axes, "the plot is drawn on start"
    assert "ao0:" in tab.ui.status.text()
    assert tab.ui.status.property("status") == "muted"


def test_build_waveform_shape(tab):
    waveform, ao0_name, ao1_name = tab.build_waveform()
    assert waveform.ndim == 2 and waveform.shape[1] == 2
    assert (ao0_name, ao1_name) == (SCAN_X, SCAN_Y)


def test_beam_path_test_redraws_and_disables_time_window(tab, qtbot):
    qtbot.mouseClick(_radio(tab.test_group, "path"), Qt.MouseButton.LeftButton)
    assert tab.test() == "path"
    assert not tab.ui.tWindow.isEnabled()
    assert any(t.startswith("Beam path") for t in _titles(tab))


def test_manual_mode_unlocks_channels(tab):
    tab.ui.manual.setChecked(True)
    assert tab.ao0.isEnabled()
    assert tab.ao0.ui.signal.count() > 1
    assert not any(b.isEnabled() for b in tab.pattern_group.buttons())
    tab.ui.manual.setChecked(False)
    assert tab.ao0.signal() == SCAN_X
    assert not tab.ao0.isEnabled()


def _manual_signal_with_amplitude(tab):
    tab.ui.manual.setChecked(True)
    combo = tab.ao0.ui.signal
    names = [combo.itemText(i) for i in range(combo.count())]
    name = next(n for n in names if "amplitude" in USES_PARAMS[n])
    combo.setCurrentText(name)
    tab.ao0._on_select()
    return name


def test_invalid_number_shows_error_on_enter(tab, qtbot, errors):
    _manual_signal_with_amplitude(tab)
    entry = tab.ao0.entries["amplitude"]
    assert entry.isEnabled()
    entry.setText("abc")
    qtbot.keyClick(entry, Qt.Key.Key_Return)
    assert errors and errors[-1][0] == "Invalid input"
    assert "abc" in errors[-1][1]


def test_over_limit_signal_shows_red_warning(tab, qtbot):
    _manual_signal_with_amplitude(tab)
    entry = tab.ao0.entries["amplitude"]
    entry.setText("20")
    qtbot.keyClick(entry, Qt.Key.Key_Return)
    assert "WARNING" in tab.ui.status.text()
    assert tab.ui.status.property("status") == "warn"


@pytest.mark.parametrize("text", ["nan", "inf"])
def test_signal_parameters_must_be_finite(tab, text):
    _manual_signal_with_amplitude(tab)
    tab.ao0.entries["amplitude"].setText(text)
    with pytest.raises(ValueError, match="finite"):
        tab.build_waveform()


@pytest.mark.parametrize("text", ["nan", "inf", "-inf", "-5", "0", "abc"])
def test_time_window_must_be_positive(tab, qtbot, errors, text):
    before = tab.figure.axes[0].get_xlim()
    tab.ui.tWindow.setText(text)
    qtbot.keyClick(tab.ui.tWindow, Qt.Key.Key_Return)
    assert errors and errors[-1][0] == "Invalid input"
    assert text in errors[-1][1]
    assert tab.figure.axes[0].get_xlim() == before, "the plot is left as it was"


def test_empty_time_window_shows_the_whole_signal(tab, qtbot, errors):
    tab.ui.tWindow.clear()
    qtbot.keyClick(tab.ui.tWindow, Qt.Key.Key_Return)
    assert not errors
    waveform, _, _ = tab.build_waveform()
    assert tab.figure.axes[0].get_xlim()[1] >= (len(waveform) - 1) / scan_rate()
