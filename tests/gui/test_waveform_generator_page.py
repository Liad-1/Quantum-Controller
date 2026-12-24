"""
The Waveform Generator page: choosing a myDAQ or mioDAQ, connecting, and
driving the device's channels (on simulated devices and a faked NI driver).
"""

from types import SimpleNamespace

import pytest
from nidaqmx.constants import ProductCategory
from PySide6.QtCore import Qt

from app.gui.app import make_application
from app.gui.mydaq import DeviceSession, WaveformGeneratorPage
from app.hardware.mydaq import MIODAQ, MYDAQ, SIMULATED
from app.waveforms.signals import SINE


def ni_device(name, kind, simulated=False):
    """A stand-in for an nidaqmx Device of `kind`."""
    return SimpleNamespace(
        name=name, is_simulated=simulated,
        product_type="myDAQ" if kind == MYDAQ else "USB-6451",
        product_category=ProductCategory.MIODAQ if kind == MIODAQ else ProductCategory.USBDAQ)


@pytest.fixture
def page(qtbot):
    make_application()
    p = WaveformGeneratorPage(DeviceSession(), auto_connect=False, simulated=True)
    qtbot.addWidget(p)
    p.show()
    yield p
    p.shutdown()


def connect(page, kind=MYDAQ):
    page.ui.generator.setCurrentText(kind)
    page.device_panel.set_kind(kind)
    page.device_panel.ui.device.setCurrentText(SIMULATED)
    assert page.device_panel.connect_device()


def enabled_kinds(page):
    combo = page.ui.generator
    return [combo.itemText(i) for i in range(combo.count()) if combo.model().item(i).isEnabled()]


def test_connect_and_disconnect(page, qtbot):
    ui = page.device_panel.ui
    ui.device.setCurrentText(SIMULATED)
    qtbot.mouseClick(ui.connectButton, Qt.MouseButton.LeftButton)
    assert page.session.connected
    assert ui.connectButton.text() == "Disconnect"
    assert not ui.device.isEnabled() and not page.ui.generator.isEnabled()

    qtbot.mouseClick(ui.connectButton, Qt.MouseButton.LeftButton)
    assert not page.session.connected
    assert ui.status.text() == "Not connected"
    assert page.ui.generator.isEnabled()


def test_simulated_device_offers_both_kinds(page):
    assert enabled_kinds(page) == [MYDAQ, MIODAQ]


@pytest.mark.parametrize("kind, lines", [(MYDAQ, 8), (MIODAQ, 16)])
def test_channels_of_the_device_are_listed(page, kind, lines):
    assert not page.ui.analogBox.isEnabled() and not page.ui.digitalBox.isEnabled()
    connect(page, kind)
    assert page.session.device.kind == kind
    assert [p.title() for p in page.outputs.panels] == ["ao0", "ao1"]
    assert list(page.outputs.levels) == [f"port0/line{i}" for i in range(lines)]
    assert page.ui.analogBox.isEnabled() and page.ui.digitalBox.isEnabled()
    page.device_panel.disconnect_device()
    assert page.outputs.panels == [] and page.outputs.levels == {}


def test_digital_line_is_set_at_once(page):
    connect(page)
    box = page.outputs.levels["port0/line3"]
    assert box.currentIndex() == -1, "not set until chosen"
    box.setCurrentIndex(1)
    box.activated.emit(1)
    assert page.session.device.do_states == {"port0/line3": True}
    box.setCurrentIndex(0)
    box.activated.emit(0)
    assert page.session.device.do_states == {"port0/line3": False}


def test_output_plays_and_locks_everything_but_stop(page, errors):
    connect(page)
    ao0, ao1 = page.outputs.panels
    ao0.ui.signal.setCurrentText(SINE)
    ao0.ui.frequency.setText("7.3")
    page.outputs.start()
    assert not errors
    device = page.session.device
    assert device.outputting and page.session.busy
    waveform, rate = device._playing
    assert waveform.shape[1] == 2 and abs(waveform[:, 0]).max() > 0
    assert not waveform[:, 1].any(), "ao1 stays at Zero"
    assert page.ui.startButton.text() == "Stop output" and page.ui.startButton.isEnabled()
    assert not ao0.isEnabled() and not ao1.isEnabled()
    assert not page.ui.generator.isEnabled()
    assert not page.device_panel.ui.connectButton.isEnabled()
    assert "Playing" in page.ui.outputStatus.text()

    page.ui.startButton.click()
    assert not device.outputting and not page.session.busy
    assert device.last_output == (0.0, 0.0)
    assert ao0.isEnabled() and page.device_panel.ui.connectButton.isEnabled()


@pytest.mark.parametrize("field, value", [("frequency", "0"), ("frequency", "1e9"),
                                          ("amplitude", "50"), ("offset", "abc")])
def test_bad_wave_is_refused(page, errors, field, value):
    connect(page)
    panel = page.outputs.panels[0]
    panel.ui.signal.setCurrentText(SINE)
    getattr(panel.ui, field).setText(value)
    page.outputs.start()
    assert errors[-1][0] == "Invalid input"
    assert not page.session.device.outputting and not page.session.busy


def test_shutdown_stops_the_output(page):
    connect(page)
    page.outputs.start()
    device = page.session.device
    page.shutdown()
    assert not device.outputting and not page.session.connected and not page.session.busy


@pytest.fixture
def real_page(qtbot, monkeypatch):
    """(page, found): the page without simulated devices, on a PC whose NI
    devices are the list `found`."""
    import app.gui.mydaq.session as session_mod
    import app.hardware.mydaq as mydaq
    make_application()
    found = []
    monkeypatch.setattr(mydaq.System, "local", lambda: SimpleNamespace(devices=found))

    def fail(name, kind):
        raise RuntimeError("in use")
    monkeypatch.setattr(session_mod, "open_device", fail)
    p = WaveformGeneratorPage(DeviceSession(), auto_connect=False)
    qtbot.addWidget(p)
    return p, found


def finish(qtbot, start):
    """start(on_finished) (refresh or auto_connect), then wait until it has ended."""
    done = []
    start(lambda: done.append(True))
    qtbot.waitUntil(lambda: bool(done), timeout=3_000)


def test_kinds_without_a_device_are_greyed_out(real_page, qtbot):
    page, found = real_page
    assert enabled_kinds(page) == []
    found.append(ni_device("Dev1", MIODAQ))
    found.append(SimpleNamespace(name="Dev2", is_simulated=False, product_type="USB-6001",
                                 product_category=ProductCategory.USBDAQ))  # neither
    finish(qtbot, page.device_panel.refresh)
    assert enabled_kinds(page) == [MIODAQ]
    assert page.ui.generator.currentText() == MIODAQ, "the available kind is chosen"
    assert page.device_panel.device_names() == ["Dev1"]


def test_auto_connect_finds_the_kind_that_is_there(real_page, qtbot):
    page, found = real_page
    assert page.ui.generator.currentText() == MYDAQ
    found.append(ni_device("Dev1", MIODAQ))
    finish(qtbot, page.device_panel.auto_connect)
    assert page.ui.generator.currentText() == MIODAQ
    assert "Could not open Dev1" in page.device_panel.ui.status.text()


def test_no_simulated_device_in_normal_mode(real_page, qtbot):
    page, found = real_page
    panel = page.device_panel
    found.append(ni_device("NI MAX simulated", MYDAQ, simulated=True))
    finish(qtbot, panel.auto_connect)
    assert panel.device_names() == []
    assert not page.session.connected
    assert "No myDAQ found" in panel.ui.status.text()
    assert not panel.ui.connectButton.isEnabled()


def test_failed_device_does_not_fall_back_in_normal_mode(real_page, qtbot):
    page, found = real_page
    panel = page.device_panel
    found.append(ni_device("myDAQ1", MYDAQ))
    finish(qtbot, panel.auto_connect)
    assert panel.device_names() == ["myDAQ1"]
    assert not page.session.connected
    assert "Could not open myDAQ1" in panel.ui.status.text()
    assert panel.ui.connectButton.isEnabled(), "can be retried"


def test_the_page_does_not_wait_for_the_driver(qtbot, monkeypatch):
    """Building the page does not ask the NI driver for its devices: that can
    take minutes (e.g. while the NI Device Loader service is stopped)."""
    import app.gui.mydaq.device_panel as device_panel

    def never(simulated):
        raise AssertionError("searched while building the page")
    monkeypatch.setattr(device_panel, "find_devices", never)
    make_application()
    p = WaveformGeneratorPage(DeviceSession(), auto_connect=False, simulated=True)
    qtbot.addWidget(p)
    assert p.device_panel.device_names() == [SIMULATED], "usable at once"
    assert p.device_panel.ui.status.text() == "Not connected"


def test_a_slow_search_keeps_the_window_responsive(real_page, qtbot, monkeypatch):
    """The search runs in the background, with the panel greyed out; a second
    request while it runs waits for it instead of searching again."""
    import threading

    import app.gui.mydaq.device_panel as device_panel
    page, _found = real_page
    panel = page.device_panel
    release, calls = threading.Event(), []

    def slow(simulated):
        calls.append(simulated)
        release.wait(5)
        return [("myDAQ1", MYDAQ)]
    monkeypatch.setattr(device_panel, "find_devices", slow)
    done = []
    panel.refresh(lambda: done.append("refresh"))
    panel.auto_connect(lambda: done.append("auto_connect"))  # joins the running search
    assert "Looking for" in panel.ui.status.text()
    assert not panel.ui.refreshButton.isEnabled() and not panel.ui.connectButton.isEnabled()
    release.set()
    qtbot.waitUntil(lambda: len(done) == 2, timeout=3_000)
    assert done == ["refresh", "auto_connect"] and len(calls) == 1
    assert panel.device_names() == ["myDAQ1"]
    assert "Could not open myDAQ1" in panel.ui.status.text()
    assert panel.ui.refreshButton.isEnabled()


@pytest.fixture
def debug_page(qtbot):
    """The page in debug mode: the signal configuration sets the analog outputs."""
    from app.gui.signal_tab import SignalTab
    make_application()
    tab = SignalTab()
    p = WaveformGeneratorPage(DeviceSession(), auto_connect=False, simulated=True,
                              signal_tab=tab)
    qtbot.addWidget(p)
    p.show()
    yield p, tab
    p.shutdown()


def test_debug_mode_offers_raster_and_serpentine(debug_page):
    from app.waveforms.signals import RASTER_X, SERPENTINE_X
    page, tab = debug_page
    connect(page, MIODAQ)
    assert page.outputs.panels == [], "the signal configuration takes their place"
    assert len(page.outputs.levels) == 16, "the digital lines are still listed"
    tab.ui.manual.setChecked(True)
    options = [tab.ao0.ui.signal.itemText(i) for i in range(tab.ao0.ui.signal.count())]
    assert RASTER_X in options and SERPENTINE_X in options and SINE in options


def test_debug_mode_plays_the_configured_signal(debug_page, errors):
    from app.config import CLOCK_RATE
    page, tab = debug_page
    connect(page)
    page.outputs.start()
    assert not errors
    waveform, rate = page.session.device._playing
    assert rate == CLOCK_RATE
    assert (waveform == tab.build_waveform()[0]).all(), "the scan Imaging sends"
    assert not tab.ui.scanBox.isEnabled() and tab.ui.testBox.isEnabled()
    page.outputs.stop()
    assert tab.ui.scanBox.isEnabled()


@pytest.mark.parametrize("name, column", [("Raster scan X", 0), ("Serpentine scan Y", 1)])
def test_a_channel_can_send_a_scan(page, errors, name, column):
    from app.config import CLOCK_RATE
    from app.waveforms.raster import get_scan
    from app.waveforms.signals import SCAN_SIGNALS
    connect(page)
    ao0, ao1 = page.outputs.panels
    options = [ao0.ui.signal.itemText(i) for i in range(ao0.ui.signal.count())]
    assert {"Raster scan X", "Raster scan Y", "Serpentine scan X",
            "Serpentine scan Y", SINE} <= set(options)
    ao0.ui.signal.setCurrentText(name)
    ao0._on_select()
    assert not ao0.ui.frequency.isEnabled(), "a scan has no parameters"
    ao1.ui.signal.setCurrentText(SINE)
    page.outputs.start()
    assert not errors
    waveform, rate = page.session.device._playing
    scan = get_scan(SCAN_SIGNALS[name][1])[0]
    assert rate == CLOCK_RATE and len(waveform) == len(scan)
    assert (waveform[:, 0] == scan[:, column]).all()
    assert abs(waveform[:, 1]).max() > 0, "the sine plays beside it, at the scan's rate"


def test_wave_too_fast_for_the_scan_rate_is_refused(page, errors):
    connect(page)
    ao0, ao1 = page.outputs.panels
    ao0.ui.signal.setCurrentText("Raster scan X")
    ao1.ui.signal.setCurrentText(SINE)
    ao1.ui.frequency.setText("1000")
    page.outputs.start()
    assert errors[-1][0] == "Invalid input" and "with a scan" in errors[-1][1]
    assert not page.session.device.outputting


# --- without the NI driver ----------------------------------------------------
PROBLEM = "The NI-DAQmx driver is not installed."


def test_without_driver_the_page_is_greyed_out_and_says_why(qtbot):
    make_application()
    p = WaveformGeneratorPage(DeviceSession(), auto_connect=False, daq_problem=PROBLEM)
    qtbot.addWidget(p)
    p.show()
    assert not p.ui.generator.isEnabled()
    assert not p.device_panel.isEnabled()
    assert not p.ui.analogBox.isEnabled()
    assert not p.ui.digitalBox.isEnabled()
    assert p.problem_label.isVisible() and p.problem_label.isEnabled()
    assert PROBLEM in p.problem_label.text()
    assert p.problem_label.property("status") == "warn"

    reports = []
    p.checked.connect(lambda *args: reports.append(args))
    p._startup()
    assert reports == [(MYDAQ, False, PROBLEM), (MIODAQ, False, PROBLEM)]


def test_without_driver_debug_mode_keeps_the_simulated_device(qtbot):
    make_application()
    p = WaveformGeneratorPage(DeviceSession(), auto_connect=False, simulated=True,
                              daq_problem=PROBLEM)
    qtbot.addWidget(p)
    p.show()
    assert p.device_panel.isEnabled() and p.ui.generator.isEnabled()
    assert "Only the simulated device" in p.problem_label.text()
    connect(p)
    assert p.ui.analogBox.isEnabled()
    p.shutdown()


def test_with_driver_no_message(page):
    assert not page.problem_label.isVisible()
