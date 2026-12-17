"""
The main window: tabs, select boxes, --debug and shutdown.
"""

import pytest

from app.gui.app import App, make_application, parse_args
from app.hardware.mydaq import SIMULATED
from app.waveforms.signals import SCAN_X, SCAN_Y


@pytest.fixture
def make_window(qtbot):
    def make(**kwargs):
        make_application()
        w = App(auto_connect=False, **kwargs)
        qtbot.addWidget(w)
        w.show()
        return w
    return make


def _tabs(window):
    return [window.ui.tabs.tabText(i) for i in range(window.ui.tabs.count())]


def _choices(tab):
    return [tab.ui.selector.itemText(i) for i in range(tab.ui.selector.count())]


def test_two_tabs_by_default(make_window):
    window = make_window()
    assert _tabs(window) == ["Scan config", "Instruments"]
    assert not window.signal_tab.isVisible()


def test_scan_config_starts_blank_with_the_title(make_window):
    window = make_window()
    assert _choices(window.scan_tab) == ["", "Imaging"]
    assert window.scan_tab.ui.selector.currentText() == ""
    assert window.title_page.isVisible() and not window.imaging_page.isVisible()
    assert not window.title_page._picture.isNull(), "the picture loads"
    window.scan_tab.ui.selector.setCurrentText("Imaging")
    assert window.imaging_page.isVisible() and not window.title_page.isVisible()


def test_debug_adds_signal_configuration(make_window):
    window = make_window(debug=True)
    assert _tabs(window) == ["Scan config", "Instruments", "Signal Configuration"]


@pytest.mark.parametrize("debug", [False, True])
def test_simulated_instruments_only_with_debug(make_window, debug):
    window = make_window(debug=debug)
    for panel in (window.mydaq_page.device_panel, window.tagger_page.connect_panel):
        names = [panel.ui.device.itemText(i) for i in range(panel.ui.device.count())]
        assert any("Simulated" in name for name in names) == debug


def test_debug_option():
    assert not parse_args([])[0].debug
    args, qt_args = parse_args(["--debug", "-style", "fusion"])
    assert args.debug and qt_args == ["-style", "fusion"]


def test_select_box_switches_instrument(make_window):
    window = make_window()
    assert _choices(window.instruments_tab) == ["myDAQ", "Microscope", "Time Tagger"]
    window.ui.tabs.setCurrentWidget(window.instruments_tab)
    pages = {"myDAQ": window.mydaq_page, "Microscope": window.scope_page,
             "Time Tagger": window.tagger_page}
    for name, page in pages.items():
        window.instruments_tab.ui.selector.setCurrentText(name)
        assert [p.isVisible() for p in pages.values()] == [p is page for p in pages.values()]


def test_imaging_sends_the_scan_without_debug(make_window):
    window = make_window()
    _, ao0_name, ao1_name = window.imaging_page.loopback_panel.get_signal()
    assert (ao0_name, ao1_name) == (SCAN_X, SCAN_Y)


def test_imaging_uses_the_mydaq_connected_in_instruments(make_window):
    window = make_window(debug=True)  # offers the simulated myDAQ
    window.mydaq_page.device_panel.ui.device.setCurrentText(SIMULATED)
    assert window.mydaq_page.device_panel.connect()
    assert window.imaging_page.loopback_panel.ui.runButton.isEnabled()


def test_close_shuts_the_devices_down(make_window, monkeypatch):
    window = make_window()
    window.daq_session.open(SIMULATED)
    window.daq_session.device.set_dc(0.1, -0.1)
    closed = []
    monkeypatch.setattr(window.tagger_page, "shutdown", lambda: closed.append("tagger"))

    def fail():
        raise RuntimeError("stuck")
    monkeypatch.setattr(window.scope_page, "shutdown", fail)
    window.close()
    assert not window.daq_session.connected
    assert closed == ["tagger"], "closed although the microscope failed"
