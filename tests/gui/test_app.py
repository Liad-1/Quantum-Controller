"""
The main window: tabs, select boxes, --debug and shutdown.
"""

import pytest

import app.gui.app as app_mod
from app.config import SCAN_REQUIREMENTS
from app.gui.app import App
from app.gui.startup import make_application, parse_args
from app.hardware.mydaq import SIMULATED
from app.waveforms.signals import SCAN_X, SCAN_Y


@pytest.fixture
def make_window(qtbot):
    def make(**kwargs):
        make_application()
        w = App(**kwargs)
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
    assert _choices(window.scan_tab) == ["", "Imaging", "G2", "Lifetime"]
    assert window.scan_tab.ui.selector.currentText() == ""
    assert window.title_page.isVisible() and not window.imaging_page.isVisible()
    assert not window.title_page._picture.isNull(), "the picture loads"
    window.scan_tab.ui.selector.setCurrentText("Imaging")
    assert window.imaging_page.isVisible() and not window.title_page.isVisible()


def test_window_has_the_logo(make_window):
    sizes = {size.width() for size in make_window().windowIcon().availableSizes()}
    assert {16, 32, 256} <= sizes, "the logo loads, with its small versions"


def test_debug_puts_the_signal_configuration_in_the_generator(make_window):
    window = make_window(debug=True)
    assert _tabs(window) == ["Scan config", "Instruments", "Devices"]
    window.ui.tabs.setCurrentWidget(window.instruments_tab)
    window.instruments_tab.ui.selector.setCurrentText("Waveform Generator")
    assert window.signal_tab.isVisible()
    assert window.generator_page.ui.analogBox.isAncestorOf(window.signal_tab)


@pytest.mark.parametrize("debug", [False, True])
def test_simulated_instruments_only_with_debug(make_window, debug):
    window = make_window(debug=debug)
    for panel in (window.generator_page.device_panel, window.tagger_page.connect_panel,
                  window.coolled_page.connect_panel):
        names = [panel.ui.device.itemText(i) for i in range(panel.ui.device.count())]
        assert any("Simulated" in name for name in names) == debug


def test_debug_option():
    assert not parse_args([])[0].debug
    args, qt_args = parse_args(["--debug", "-style", "fusion"])
    assert args.debug and qt_args == ["-style", "fusion"]


def test_select_box_switches_instrument(make_window):
    window = make_window()
    assert _choices(window.instruments_tab) == ["Waveform Generator", "NikonTE2000",
                                                "Time Tagger", "Light Source"]
    window.ui.tabs.setCurrentWidget(window.instruments_tab)
    pages = {"Waveform Generator": window.generator_page, "NikonTE2000": window.scope_page,
             "Time Tagger": window.tagger_page, "Light Source": window.light_page}
    for name, page in pages.items():
        window.instruments_tab.ui.selector.setCurrentText(name)
        assert [p.isVisible() for p in pages.values()] == [p is page for p in pages.values()]


def test_imaging_sends_the_scan_without_debug(make_window):
    window = make_window()
    _, ao0_name, ao1_name = window.imaging_page.loopback_panel.get_signal()
    assert (ao0_name, ao1_name) == (SCAN_X, SCAN_Y)


def test_imaging_uses_the_mydaq_connected_in_instruments(make_window):
    window = make_window(debug=True)  # offers the simulated myDAQ
    window.generator_page.device_panel.ui.device.setCurrentText(SIMULATED)
    assert window.generator_page.device_panel.connect_device()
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


@pytest.fixture
def two_roles(monkeypatch):
    """Fixed requirements, whatever config.py says."""
    monkeypatch.setattr(app_mod, "SCAN_REQUIREMENTS", {"Imaging": {
        "Optics": ["NikonTE2000"], "Photon counter": ["Time Tagger"]}})


def test_scan_is_online_when_its_devices_are_available(make_window, two_roles):
    window = make_window()
    status = window.scan_tab.ui.status
    assert status.text() == "", "no scan selected"
    window.scan_tab.ui.selector.setCurrentText("Imaging")
    assert status.text() == "Checking Optics (NikonTE2000), Photon counter (Time Tagger)…"
    window.generator_page.checked.emit("myDAQ", False, "")  # not on Imaging's list
    window.scope_page.checked.emit(True, "")
    assert status.text() == "Checking Photon counter (Time Tagger)…"
    window.tagger_page.checked.emit(True, "")
    assert status.text() == "Online" and status.property("status") == "ok"


def test_scan_is_offline_for_the_session_when_a_device_is_missing(make_window, two_roles):
    window = make_window()
    window.scan_tab.ui.selector.setCurrentText("Imaging")
    window.scope_page.checked.emit(True, "")
    window.tagger_page.checked.emit(False, "not found")
    status = window.scan_tab.ui.status
    assert status.text() == "Offline - not available: Photon counter (Time Tagger)"
    assert status.property("status") == "warn"


def test_device_the_app_does_not_have_is_not_available(make_window, monkeypatch):
    monkeypatch.setattr(app_mod, "SCAN_REQUIREMENTS", {"G2": {"Photon source": ["Other"]}})
    window = make_window()
    window.scan_tab.ui.selector.setCurrentText("G2")
    assert window.scan_tab.ui.status.text() == "Offline - not available: Photon source (Other)"


def test_debug_lists_the_devices(make_window):
    window = make_window(debug=True)
    tab = window.ui.tabs.widget(2)
    window.generator_page.checked.emit("myDAQ", True, "Connected: myDAQ1")
    window.scope_page.checked.emit(False, "Could not connect")
    window.coolled_page.checked.emit(False, "No pE-4000 found.")
    rows = [[tab.table.item(r, c).text() for c in range(3)] for r in range(5)]
    assert rows == [["myDAQ", "Available", "Connected: myDAQ1"],
                    ["mioDAQ", "Checking…", ""],
                    ["NikonTE2000", "Not available", "Could not connect"],
                    ["Time Tagger", "Checking…", ""],
                    ["CoolLED pE-4000", "Not available", "No pE-4000 found."]]
    assert tab.summary.text() == "Available at start-up: myDAQ"
    window.scan_tab.ui.selector.setCurrentText("Imaging")
    assert window.scan_tab.ui.status.text() == ""


def test_startup_check_reports_every_device(make_window, qtbot, monkeypatch):
    """The real start-up path, with no device found (debug: only simulated ones)."""
    import app.gui.microscope.session as scope_session
    import app.gui.mydaq.device_panel as device_panel
    import app.gui.coolled.session as light_session
    import app.gui.timetagger.session as tagger_session

    def no_mm(_path):
        raise FileNotFoundError("Micro-Manager install not found")
    window = make_window(debug=True)
    monkeypatch.setattr(scope_session, "find_mm", no_mm)
    monkeypatch.setattr(device_panel, "find_devices", lambda simulated: [(SIMULATED, None)])
    monkeypatch.setattr(tagger_session, "list_taggers", lambda: [])
    monkeypatch.setattr(light_session, "find_ports", lambda: [])
    for page in (window.generator_page, window.scope_page, window.tagger_page,
                 window.coolled_page):
        page.startup()
    check = window.device_check
    qtbot.waitUntil(lambda: not check.checking(check.results), timeout=3_000)
    assert window.daq_session.connected, "to the simulated myDAQ, which does not count"
    assert check.available() == []
    assert "Micro-Manager install not found" in check.results["NikonTE2000"][1]
    assert "No Time Tagger found" in check.results["Time Tagger"][1]
    assert "No pE-4000 found" in check.results["CoolLED pE-4000"][1]
    assert not window.coolled_page.session.connected, "never to the simulated one"


def test_only_the_generator_kind_connected_is_available(make_window, monkeypatch):
    window = make_window()
    page = window.generator_page

    class FakeMioDaq:
        name, kind = "mioDAQ1", "mioDAQ"
    def auto_connect(on_finished):
        window.daq_session.device = FakeMioDaq()
        on_finished()
    monkeypatch.setattr(page.device_panel, "auto_connect", auto_connect)
    page.startup()
    results = window.device_check.results
    assert results["mioDAQ"][0] and not results["myDAQ"][0]
    assert results["myDAQ"][1] == "Not connected: the app uses the mioDAQ"
    window.daq_session.device = None  # nothing real to close


def test_one_available_substitute_is_enough(make_window, monkeypatch):
    monkeypatch.setattr(app_mod, "SCAN_REQUIREMENTS",
                        {"Imaging": {"Photon counter": ["Time Tagger", "myDAQ"]}})
    window = make_window()
    window.scan_tab.ui.selector.setCurrentText("Imaging")
    status, check = window.scan_tab.ui.status, window.device_check
    counters = ["Time Tagger", "myDAQ"]

    window.tagger_page.checked.emit(False, "")
    assert status.text().startswith("Checking"), "the myDAQ may still fill the role"
    window.generator_page.checked.emit("myDAQ", True, "")
    assert status.text() == "Online"
    assert check.choose(counters) == "myDAQ"

    window.tagger_page.checked.emit(True, "")
    assert check.choose(counters) == "Time Tagger", "the preferred one"

    window.tagger_page.checked.emit(False, "")
    window.generator_page.checked.emit("myDAQ", False, "")
    assert status.text() == ("Offline - not available: "
                             "Photon counter (Time Tagger or myDAQ)")


def test_scan_requirements_name_real_scans_and_devices(make_window):
    window = make_window()
    for scan, roles in SCAN_REQUIREMENTS.items():
        assert scan in _choices(window.scan_tab)
        for role, devices in roles.items():
            assert devices and set(devices) <= set(window.device_check.results), role


def test_light_source_lists_the_coolled(make_window):
    window = make_window()
    assert _choices(window.light_page) == ["CoolLED pE-4000"]
    window.ui.tabs.setCurrentWidget(window.instruments_tab)
    window.instruments_tab.ui.selector.setCurrentText("Light Source")
    assert window.coolled_page.isVisible()
