"""
The main window and the Signal Configuration tab.
"""

import pytest
from PySide6.QtCore import Qt

from app.gui.app import App, make_application
from app.hardware.mydaq import SIMULATED
from app.waveforms.signals import SCAN_X, SCAN_Y, USES_PARAMS


@pytest.fixture
def window(qtbot):
    make_application()
    w = App(auto_connect=False)
    qtbot.addWidget(w)
    w.show()
    return w


def _titles(window):
    return [ax.get_title() for ax in window.figure.axes]


def _radio(group, value):
    return next(b for b in group.buttons() if b.property("value") == value)


def test_window_builds_with_three_tabs(window):
    tabs = window.ui.tabs
    assert [tabs.tabText(i) for i in range(tabs.count())] == [
        "Signal Configuration", "Output Test", "MicroScope"]


def test_starts_locked_on_scan_signals_and_plots(window):
    assert window.ao0.signal() == SCAN_X
    assert window.ao1.signal() == SCAN_Y
    assert not window.ao0.isEnabled()
    assert window.figure.axes, "the plot is drawn on start"
    assert "ao0:" in window.ui.status.text()
    assert window.ui.status.property("status") == "muted"


def test_build_waveform_shape(window):
    waveform, ao0_name, ao1_name = window.build_waveform()
    assert waveform.ndim == 2 and waveform.shape[1] == 2
    assert (ao0_name, ao1_name) == (SCAN_X, SCAN_Y)


def test_beam_path_test_redraws_and_disables_time_window(window, qtbot):
    qtbot.mouseClick(_radio(window.test_group, "path"), Qt.MouseButton.LeftButton)
    assert window.test() == "path"
    assert not window.ui.tWindow.isEnabled()
    assert any(t.startswith("Beam path") for t in _titles(window))


def test_manual_mode_unlocks_channels(window):
    window.ui.manual.setChecked(True)
    assert window.ao0.isEnabled()
    assert window.ao0.ui.signal.count() > 1
    assert not any(b.isEnabled() for b in window.pattern_group.buttons())
    window.ui.manual.setChecked(False)
    assert window.ao0.signal() == SCAN_X
    assert not window.ao0.isEnabled()


def _manual_signal_with_amplitude(window):
    window.ui.manual.setChecked(True)
    combo = window.ao0.ui.signal
    names = [combo.itemText(i) for i in range(combo.count())]
    name = next(n for n in names if "amplitude" in USES_PARAMS[n])
    combo.setCurrentText(name)
    window.ao0._on_select()
    return name


def test_invalid_number_shows_error_on_enter(window, qtbot, errors):
    _manual_signal_with_amplitude(window)
    entry = window.ao0.entries["amplitude"]
    assert entry.isEnabled()
    entry.setText("abc")
    qtbot.keyClick(entry, Qt.Key.Key_Return)
    assert errors and errors[-1][0] == "Invalid input"
    assert "abc" in errors[-1][1]


def test_over_limit_signal_shows_red_warning(window, qtbot):
    _manual_signal_with_amplitude(window)
    entry = window.ao0.entries["amplitude"]
    entry.setText("20")
    qtbot.keyClick(entry, Qt.Key.Key_Return)
    assert "WARNING" in window.ui.status.text()
    assert window.ui.status.property("status") == "warn"


def test_close_shuts_the_device_down(window, qtbot):
    panel = window.output_tab.device_panel
    panel.ui.device.setCurrentText(SIMULATED)
    assert panel.connect()
    session = window.output_tab.session
    session.device.set_dc(0.1, -0.1)
    window.close()
    assert not session.connected
    assert not window.scope_tab.session.connected
