"""
The Imaging page on the simulated mioDAQ: manual DC, loopback run.
"""

import time

import numpy as np
import pytest
from PySide6.QtCore import Qt

from app import config
from app.gui.app import App
from app.gui.imaging import ImagingPage
from app.gui.miodaq import DeviceSession
from app.gui.timetagger.session import TaggerSession
from app.gui.startup import check_settings, make_application
from app.hardware.miodaq import SIMULATED
from app.hardware.timetagger import SimulatedTagger
from app.settings import read_settings
from app.waveforms.raster import get_scan
from app.waveforms.signals import SCAN_X, SCAN_Y

RATE = 400


def small_signal():
    """A short ramp (0.1 s): keeps the loopback run quick."""
    ramp = np.linspace(-0.2, 0.2, 40)
    return np.column_stack([ramp, -ramp]), "ramp", "ramp inverted"


@pytest.fixture
def page(qtbot):
    make_application()
    session = DeviceSession()
    t = ImagingPage(session, TaggerSession(), get_signal=small_signal)
    qtbot.addWidget(t)
    t.show()
    yield t
    t.shutdown()
    session.close()


def connect_simulated(page):
    page.session.open(SIMULATED)


def test_panels_disabled_until_connected(page):
    assert not page.dc_panel.ui.inputs.isEnabled()
    assert not page.loopback_panel.ui.runButton.isEnabled()
    connect_simulated(page)
    assert page.dc_panel.ui.inputs.isEnabled()
    assert page.loopback_panel.ui.runButton.isEnabled()


def test_status_names_the_device(page):
    assert "not connected" in page.ui.deviceStatus.text()
    connect_simulated(page)
    assert page.ui.deviceStatus.text() == "mioDAQ: simulated (no hardware)"


def test_without_driver_the_panels_are_greyed_out_and_it_says_why(qtbot, driver_problem):
    make_application()
    driver_problem("The NI-DAQmx driver is not installed.")
    t = ImagingPage(DeviceSession(), TaggerSession(), get_signal=small_signal)
    qtbot.addWidget(t)
    t.show()
    assert not t.dc_panel.ui.inputs.isEnabled()
    assert not t.loopback_panel.ui.runButton.isEnabled()
    status = t.ui.deviceStatus
    assert status.isEnabled() and status.property("status") == "warn"
    assert "NI-DAQmx driver is not installed" in status.text()


def test_without_driver_debug_mode_can_still_connect_the_simulated_device(qtbot, driver_problem):
    make_application()
    driver_problem("The NI-DAQmx driver is not installed.")
    t = ImagingPage(DeviceSession(), TaggerSession(), get_signal=small_signal,
                    simulated=True)
    qtbot.addWidget(t)
    assert "not connected" in t.ui.deviceStatus.text()


def test_dc_step_go_to_and_zero(page, qtbot):
    connect_simulated(page)
    dc = page.dc_panel
    qtbot.mouseClick(dc.ui.xPlus, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == pytest.approx((page.dc_panel.step_v[0], 0.0))
    qtbot.mouseClick(dc.ui.yMinus, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == pytest.approx((page.dc_panel.step_v[0], -page.dc_panel.step_v[1]))

    dc.ui.goX.setText("0.5")
    dc.ui.goY.setText("-0.3")
    qtbot.mouseClick(dc.ui.goButton, Qt.MouseButton.LeftButton)
    assert dc.steps == [5, -3]

    qtbot.mouseClick(dc.ui.zeroButton, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == (0.0, 0.0)
    assert dc.ui.errorLabel.text() == ""


def test_dc_go_to_outside_grid_is_refused(page, qtbot):
    connect_simulated(page)
    dc = page.dc_panel
    dc.ui.goX.setText("1000")
    dc.ui.goY.setText("0")
    qtbot.keyClick(dc.ui.goX, Qt.Key.Key_Return)
    assert "outside the scan grid" in dc.ui.errorLabel.text()
    assert page.session.device.last_output == (0.0, 0.0)


@pytest.mark.parametrize("text", ["nan", "inf", "-inf", "1e308", "abc", ""])
@pytest.mark.parametrize("axis", [0, 1])
def test_dc_go_to_needs_real_numbers(page, text, axis):
    connect_simulated(page)
    dc = page.dc_panel
    for ch, entry in enumerate(dc.targets):
        entry.setText(text if ch == axis else "0")
    dc.go_to()
    assert "must be numbers" in dc.ui.errorLabel.text()
    assert page.session.device.last_output == (0.0, 0.0)


@pytest.mark.parametrize("sign, towards, away", [(1, "xPlus", "xMinus"),
                                                 (-1, "xMinus", "xPlus")])
def test_dc_steps_into_a_grid_without_zero(page, qtbot, sign, towards, away):
    connect_simulated(page)
    dc = page.dc_panel
    dc.bounds_um[0] = (0.2, 0.4) if sign > 0 else (-0.4, -0.2)  # 0 V is 2 pixels outside
    qtbot.mouseClick(getattr(dc.ui, away), Qt.MouseButton.LeftButton)
    assert dc.steps[0] == 0 and "outside the scan grid" in dc.ui.errorLabel.text()

    for pixel in (1, 2, 3, 4):  # up to the grid, then across it
        qtbot.mouseClick(getattr(dc.ui, towards), Qt.MouseButton.LeftButton)
        assert dc.steps[0] == sign * pixel and dc.ui.errorLabel.text() == ""
    qtbot.mouseClick(getattr(dc.ui, towards), Qt.MouseButton.LeftButton)
    assert dc.steps[0] == sign * 4 and "at the edge" in dc.ui.errorLabel.text()

    for _ in range(3):  # back, but not out again
        qtbot.mouseClick(getattr(dc.ui, away), Qt.MouseButton.LeftButton)
    assert dc.steps[0] == sign * 2 and "at the edge" in dc.ui.errorLabel.text()


def test_loopback_run_shows_results(page, qtbot, errors):
    connect_simulated(page)
    lb = page.loopback_panel
    qtbot.mouseClick(lb.ui.runButton, Qt.MouseButton.LeftButton)
    assert page.session.busy
    assert not page.dc_panel.ui.inputs.isEnabled()

    qtbot.waitUntil(lambda: not page.session.busy, timeout=30_000)
    assert not errors
    assert lb.ui.runButton.text() == "Run"
    assert lb.ui.results.text(), "the results table is shown"
    assert lb._grid is not None, "back to the idle grid"
    device = page.session.device
    assert device.pulses.sum() == 40, "a pulse at each step of the ramp"
    assert device.do_states == {config.STEP_PULSE_LINE: False}


def long_signal():
    """60 s at 1 V: a test that waits for its end would time out."""
    return np.ones((60 * RATE, 2)), "DC", "DC"


def test_stop_ends_the_signal_at_zero_volts(page, qtbot, errors):
    connect_simulated(page)
    lb = page.loopback_panel
    lb.get_signal = long_signal
    assert not lb.ui.stopButton.isEnabled(), "nothing to stop yet"
    qtbot.mouseClick(lb.ui.runButton, Qt.MouseButton.LeftButton)
    assert lb.ui.stopButton.isEnabled()
    qtbot.waitUntil(lambda: "Showing" in lb.ui.runButton.text(), timeout=5_000)

    qtbot.mouseClick(lb.ui.stopButton, Qt.MouseButton.LeftButton)
    assert not lb.ui.stopButton.isEnabled()
    qtbot.waitUntil(lambda: not page.session.busy, timeout=5_000)
    assert not errors, "stopping is not an error"
    assert "Stopped" in lb.ui.results.text()
    assert page.session.device.last_output == (0.0, 0.0)
    assert not lb.ui.stopButton.isEnabled()
    assert lb.ui.runButton.text() == "Run" and lb.ui.runButton.isEnabled()

    lb.get_signal = small_signal  # and it can run again
    qtbot.mouseClick(lb.ui.runButton, Qt.MouseButton.LeftButton)
    qtbot.waitUntil(lambda: not page.session.busy, timeout=30_000)
    assert "gain" in lb.ui.results.text()


def test_shutdown_stops_a_running_test(page, qtbot):
    connect_simulated(page)
    page.loopback_panel.get_signal = long_signal
    qtbot.mouseClick(page.loopback_panel.ui.runButton, Qt.MouseButton.LeftButton)
    started = time.monotonic()
    page.shutdown()
    assert time.monotonic() - started < 10, "does not wait for the 60 s signal"
    assert not page.session.busy


def with_outputs(page, channels):
    """The connected simulated device, as if it had only `channels`."""
    page.session.device.ao_channels = channels
    page.session.notify()


def test_axes_are_labelled_with_their_channel(page):
    dc = page.dc_panel
    assert (dc.ui.xLabel.text(), dc.ui.yLabel.text()) == ("X", "Y"), "no device yet"
    connect_simulated(page)
    assert (dc.ui.xLabel.text(), dc.ui.yLabel.text()) == ("X (ao0)", "Y (ao1)")
    assert dc.ui.outputStatus.text() == "Outputs now: X (ao0) = +0.0000 V, Y (ao1) = +0.0000 V"


def test_axis_without_a_channel_is_greyed_out(page, qtbot):
    connect_simulated(page)
    dc, lb = page.dc_panel, page.loopback_panel
    with_outputs(page, ["ao1"])  # X moves up to ao1, nothing is left for Y
    assert (dc.ui.xLabel.text(), dc.ui.yLabel.text()) == ("X (ao1)", "Y (none)")
    assert dc.ui.xPlus.isEnabled() and not dc.ui.yPlus.isEnabled()
    assert not dc.ui.goY.isEnabled()
    qtbot.mouseClick(dc.ui.xPlus, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == pytest.approx((0.0, page.dc_panel.step_v[0])), "X on ao1"
    dc.ui.goX.setText("-0.2")
    dc.ui.goY.setText("not used")
    dc.go_to()
    assert dc.steps == [-2, 0] and dc.ui.errorLabel.text() == ""

    assert not lb.isEnabled() and not lb.ui.runButton.isEnabled(), "the scan needs X and Y"
    assert lb.ui.results.text() == "The mioDAQ has no analog output for Y."
    with_outputs(page, ["ao0", "ao1"])
    assert lb.isEnabled() and lb.ui.runButton.isEnabled() and lb.ui.results.text() == ""


def test_no_channels_greys_out_the_panels(page):
    connect_simulated(page)
    with_outputs(page, [])
    assert not page.dc_panel.ui.inputs.isEnabled()
    assert page.dc_panel.ui.outputStatus.text() == "The mioDAQ has no analog output for X or Y."
    assert not page.loopback_panel.isEnabled()
    assert page.loopback_panel.ui.results.text() == "The mioDAQ has no analog output for X and Y."


def test_scan_shows_the_ports_of_the_generator(page, qtbot):
    lb = page.loopback_panel
    assert "Connect a waveform generator" in lb.ui.channels.text()
    connect_simulated(page)
    assert lb.ui.channels.text() == (
        "mioDAQ: X: ao0 → ai6, Y: ao1 → ai7\n"
        "Wiring: AO0 → AI 6, AO1 → AI 7, AO GND → AI 14 and AI 15\n"
        f"Pulse at every step: {config.STEP_PULSE_LINE}")
    qtbot.waitUntil(lambda: lb.ui.inputStatus.text().startswith("Inputs now"), timeout=2_000)
    assert "X (ai6)" in lb.ui.inputStatus.text()


def test_grid_follows_dc_output(page, qtbot):
    connect_simulated(page)
    lb = page.loopback_panel
    page.dc_panel.ui.goX.setText("1")
    page.dc_panel.ui.goY.setText("1")
    page.dc_panel.go_to()
    qtbot.waitUntil(lambda: "Measured" in lb._grid.ax.get_title(), timeout=2_000)


def type_scan(panel, size, step):
    for entry, value in zip(panel.size_entries + panel.step_entries, (*size, *step)):
        entry.setText(str(value))


def test_new_scan_is_used_everywhere_and_saved(qtbot, scan_file):
    make_application()
    window = App()
    qtbot.addWidget(window)
    page, outputs = window.imaging_page, window.generator_page.outputs
    outputs._scans = {"raster": "old"}
    type_scan(page.scan_panel, (4, 2), (0.5, 0.25))
    qtbot.keyClick(page.scan_panel.ui.stepY, Qt.Key.Key_Return)

    assert read_settings(scan_file) == {"SCAN_SIZE": [4, 2], "STEP_SIZE": [0.5, 0.25],
                                         "EXPOSURE_MS": 2.5}
    assert (config.SCAN_SIZE, config.STEP_SIZE) == ([4, 2], [0.5, 0.25])
    assert page.scan_panel.ui.scanStatus.text().startswith("9 × 9 pixels")
    np.testing.assert_array_equal(window.signal_tab.build_waveform()[0], get_scan()[0])
    np.testing.assert_allclose(page.dc_panel.bounds_um, [(-2, 2), (-1, 1)])
    assert page.dc_panel.step_um == [0.5, 0.25]
    assert [len(c) for c in page.loopback_panel._grid_um] == [9, 9]
    assert outputs._scans is None
    page.shutdown()


@pytest.mark.parametrize("size, step, message", [
    (("a", 5), (0.1, 0.1), "must be numbers"), ((5, 0), (0.1, 0.1), "above 0"),
    ((5, 5), ("nan", 0.1), "above 0"), ((5, 5), (6, 0.1), "larger than the scan"),
    ((5, 5), (1e-4, 1e-4), "Too many pixels"), ((500, 5), (1, 1), "doesn't fit")])
def test_unusable_scan_is_refused(page, scan_file, size, step, message):
    before = config.SCAN_SIZE, config.STEP_SIZE
    type_scan(page.scan_panel, size, step)
    page.scan_panel.apply()
    status = page.scan_panel.ui.scanStatus
    assert message in status.text() and status.property("status") == "warn"
    assert "SCAN_CENTER" not in status.text()
    assert (config.SCAN_SIZE, config.STEP_SIZE) == before and not scan_file.exists()


@pytest.mark.parametrize("debug", [False, True])
def test_app_opens_with_a_scan_that_does_not_fit_and_run_refuses_it(
        qtbot, monkeypatch, errors, debug):
    make_application()
    monkeypatch.setattr(config, "SCAN_SIZE", [500, 5])  # X up to 250 um = 17.9 V
    monkeypatch.setattr(config, "STEP_SIZE", [5, 1])
    check_settings()  # does not exit
    window = App(debug=debug)
    qtbot.addWidget(window)
    page = window.imaging_page
    connect_simulated(page)
    assert errors == []
    page.loopback_panel.ui.runButton.click()
    assert len(errors) == 1 and "X needs" in errors[0][1]
    assert page.session.ready and page.loopback_panel._worker is None  # nothing was sent
    assert page.session.device.last_output == (0.0, 0.0)

    type_scan(page.scan_panel, (5, 5), (1, 1))  # corrected on the page: runs
    page.scan_panel.apply()
    page.loopback_panel.ui.runButton.click()
    assert len(errors) == 1 and page.session.busy
    window.close()


def test_new_scan_keeps_the_outputs_and_waits_while_busy(page):
    connect_simulated(page)
    page.dc_panel._move([10, 0])  # 1 µm
    volts = page.session.device.last_output
    type_scan(page.scan_panel, (5, 5), (0.5, 0.5))
    page.session.set_busy(True)
    assert not page.scan_panel.isEnabled()
    page.scan_panel.apply()
    assert config.STEP_SIZE == [0.1, 0.1]
    page.session.set_busy(False)
    page.scan_panel.apply()
    assert page.session.device.last_output == volts and page.dc_panel.steps == [2, 0]


def test_exposure_time_per_pixel_sets_the_rate_and_is_saved(page, qtbot, scan_file):
    connect_simulated(page)
    panel, sent = page.scan_panel, []
    assert panel.ui.exposure.text() == "2.5"
    type_scan(panel, (5, 5), (1, 1))
    panel.ui.exposure.setText("0.5")
    qtbot.keyClick(panel.ui.exposure, Qt.Key.Key_Return)
    assert config.EXPOSURE_MS == 0.5 and read_settings(scan_file)["EXPOSURE_MS"] == 0.5
    assert panel.ui.scanStatus.text() == "6 × 6 pixels, 0.024 s per scan"  # 6 lines of 6 + 2

    device = page.session.device
    play = device.play_and_record
    device.play_and_record = lambda waveform, rate, *args: (
        sent.append(rate), play(waveform, rate, *args))[1]
    page.loopback_panel.ui.runButton.click()
    qtbot.waitUntil(lambda: not page.session.busy, timeout=10_000)
    assert sent == [2000], "each step is held for 0.5 ms"


@pytest.mark.parametrize("text, message", [
    ("abc", "must be a number"), ("", "must be a number"), ("0", "0.01 to 1000 ms"),
    ("-1", "0.01 to 1000 ms"), ("nan", "0.01 to 1000 ms"), ("2000", "0.01 to 1000 ms")])
def test_unusable_exposure_time_is_refused(page, scan_file, text, message):
    page.scan_panel.ui.exposure.setText(text)
    page.scan_panel.apply()
    assert message in page.scan_panel.ui.scanStatus.text()
    assert config.EXPOSURE_MS == 2.5 and not scan_file.exists()


def test_scan_that_cannot_be_saved_is_still_used(page, monkeypatch):
    def fail(*_args):
        raise OSError("disk full")
    monkeypatch.setattr("app.gui.imaging.scan_panel.save_setting", fail)
    type_scan(page.scan_panel, (4, 4), (0.5, 0.5))
    page.scan_panel.apply()
    assert config.SCAN_SIZE == [4, 4] and "disk full" in page.scan_panel.ui.scanStatus.text()


def test_serpentine_is_used_everywhere_and_saved(qtbot, scan_file):
    make_application()
    window = App()
    qtbot.addWidget(window)
    page = window.imaging_page
    box = page.scan_panel.ui.serpentine
    assert not box.isChecked()
    page.scan_panel.ui.sizeX.setText("4")  # typed, not applied
    box.click()
    assert config.SCAN_PATTERN == "serpentine"
    assert read_settings(scan_file) == {"SCAN_PATTERN": "serpentine"}
    np.testing.assert_array_equal(window.signal_tab.build_waveform()[0],
                                  get_scan("serpentine")[0])
    assert page.scan_panel.ui.sizeX.text() == "4" and config.SCAN_SIZE == [5, 5]
    box.click()
    assert read_settings(scan_file) == {"SCAN_PATTERN": "raster"}
    np.testing.assert_array_equal(window.signal_tab.build_waveform()[0], get_scan("raster")[0])
    page.shutdown()


def test_pattern_of_the_signal_configuration_is_shown_and_kept(qtbot):
    make_application()
    window = App(debug=True)
    qtbot.addWidget(window)
    panel, tab = window.imaging_page.scan_panel, window.signal_tab
    assert not tab.ui.scanBox.isEnabled()  # until a generator is connected
    connect_simulated(window.imaging_page)
    next(b for b in tab.pattern_group.buttons() if b.property("value") == "serpentine").click()
    assert panel.ui.serpentine.isChecked()
    type_scan(panel, (4, 4), (1, 1))
    panel.apply()
    assert tab.pattern() == "serpentine" and panel.ui.serpentine.isChecked()
    window.close()


def test_serpentine_run_puts_the_counts_in_the_right_pixels(photon_page, qtbot):
    photon_page.scan_panel.ui.serpentine.click()
    run_to_end(photon_page, qtbot)
    photons = photon_page.photon_panel
    rows, columns = photons._pixels
    assert list(columns[:10]) == [0, 1, 2, 3, 4, 4, 3, 2, 1, 0]
    np.testing.assert_array_equal(photons.image[rows, columns], photons._counts)
    assert photons.ui.photonStatus.property("status") == "ok"


# --- photon image -----------------------------------------------------------------
@pytest.fixture
def photon_page(page, monkeypatch, scan_file):
    """The page with a small scan, a simulated mioDAQ and a simulated Time Tagger."""
    monkeypatch.setattr(config, "SCAN_SIZE", [4.0, 2.0])
    monkeypatch.setattr(config, "STEP_SIZE", [1.0, 1.0])
    monkeypatch.setattr(config, "PHOTON_CHANNEL", 3)
    monkeypatch.setattr(config, "PULSE_CHANNEL", 5)
    page.loopback_panel.get_signal = lambda: (get_scan()[0], SCAN_X, SCAN_Y)
    page.loopback_panel.load_scan()
    connect_simulated(page)
    session = page.photon_panel.session
    session.device = SimulatedTagger()
    session.changed.emit()
    return page


def run_to_end(page, qtbot):
    page.loopback_panel.start()
    qtbot.waitUntil(lambda: not page.session.busy, timeout=8_000)


def test_photon_channels_need_a_tagger(page):
    panel = page.photon_panel
    assert not panel.isEnabled() and not panel.wanted()
    assert "Connect a Time Tagger" in panel.ui.photonStatus.text()


def test_photon_channels_are_listed_and_saved(photon_page, scan_file):
    panel = photon_page.photon_panel
    assert panel.isEnabled()
    assert (panel.photon_channel(), panel.pulse_channel()) == (3, 5)
    for combo, text in ((panel.ui.photonChannel, "7"), (panel.ui.pulseChannel, "8")):
        combo.setCurrentText(text)
        combo.activated.emit(combo.currentIndex())
    saved = read_settings(scan_file)
    assert (saved["PHOTON_CHANNEL"], saved["PULSE_CHANNEL"]) == (7, 8)
    assert (config.PHOTON_CHANNEL, config.PULSE_CHANNEL) == (7, 8)


def test_run_shows_the_photons_of_every_pixel(photon_page, qtbot, errors, monkeypatch):
    panel, session = photon_page.photon_panel, photon_page.photon_panel.session
    device, sent = session.device, []
    start = device.start_pixels
    monkeypatch.setattr(device, "start_pixels", lambda *a: (sent.append(a), start(*a)))
    photon_page.loopback_panel.start()
    assert session.imaging and panel.counting and not panel.isEnabled()
    qtbot.waitUntil(lambda: not photon_page.session.busy, timeout=8_000)
    photon, pulse, starts, exposure = sent[0]
    assert (photon, pulse, len(starts)) == (3, 5, 15)
    assert exposure == pytest.approx(config.EXPOSURE_MS / 1000)
    assert panel.image.shape == (3, 5) and np.isfinite(panel.image).all()
    assert "15 pixels" in panel.ui.photonStatus.text()
    assert photon_page.loopback_panel._grid._image is not None, "shown after the run"
    grid = photon_page.loopback_panel._grid
    limits = grid.ax.get_xlim()
    grid.set_volts(5.0, 0.0)  # far outside the scan: the image stays as it is
    assert not grid.marker.get_visible() and not grid.ax.get_legend().get_visible()
    assert grid.ax.get_xlim() == limits and "Measured" in grid.ax.get_title()
    assert not session.imaging and device._pixels is None and panel.isEnabled()
    assert not errors
    photon_page.loopback_panel.load_scan()
    assert photon_page.loopback_panel._grid._image is None, "gone with its scan"
    assert photon_page.loopback_panel._grid.marker.get_visible()


def test_pixels_appear_as_the_point_reaches_them(photon_page, qtbot, monkeypatch):
    panel, loop = photon_page.photon_panel, photon_page.loopback_panel
    monkeypatch.setattr(config, "EXPOSURE_MS", 40.0)
    seen, show = [], panel.show_until

    def watch(t_s):
        changed = show(t_s)
        if np.isfinite(t_s):
            seen.append((t_s, np.isfinite(panel.image).sum(), panel._done))
        return changed
    monkeypatch.setattr(panel, "show_until", watch)
    run_to_end(photon_page, qtbot)
    for t_s, shown, done in seen:
        assert shown == min(done, (panel._starts_s <= t_s).sum())
    assert any(shown < done for _, shown, done in seen), "counted ones wait for the point"
    assert len({shown for _, shown, _ in seen}) > 8, "a few at a time"
    assert np.isfinite(panel.image).all()


def test_same_channel_for_both_is_refused(photon_page, errors):
    photon_page.photon_panel.ui.pulseChannel.setCurrentText("3")
    photon_page.loopback_panel.start()
    assert errors[-1][0] == "Invalid input" and "must differ" in errors[-1][1]
    assert not photon_page.session.busy and not photon_page.photon_panel.session.imaging


def test_choosing_the_pulse_channel_sets_its_trigger_level(photon_page):
    combo = photon_page.photon_panel.ui.pulseChannel
    device = photon_page.photon_panel.session.device
    combo.setCurrentText("7")
    combo.activated.emit(combo.currentIndex())
    assert config.PULSE_CHANNEL == 7 and device.trigger_level(7) == config.PULSE_TRIGGER_V


def test_photon_channel_off_runs_without_an_image(photon_page, qtbot, errors):
    photon_page.photon_panel.ui.photonChannel.setCurrentText("Off")
    run_to_end(photon_page, qtbot)
    assert photon_page.photon_panel.image is None and not errors


@pytest.mark.parametrize("done, spread, message", [
    (0, 1, "No pulses on channel 5"), (9, 1, "Only 9 of 15"), (15, 2, "do not fit")])
def test_wrong_pulses_are_reported(photon_page, qtbot, monkeypatch, done, spread, message):
    panel = photon_page.photon_panel
    device = panel.session.device
    monkeypatch.setattr(device, "pixels", lambda last=False: (np.full(15, 7), done))
    monkeypatch.setattr(device, "pixel_times", lambda: panel._starts_s * spread)
    run_to_end(photon_page, qtbot)
    status = panel.ui.photonStatus
    assert message in status.text() and status.property("status") == "warn"
    assert (panel.image is None) == (done == 0)


def test_tagger_failing_does_not_stop_the_scan(photon_page, qtbot, errors, monkeypatch):
    panel = photon_page.photon_panel

    def unplugged(last=False):
        raise RuntimeError("unplugged")
    monkeypatch.setattr(panel.session.device, "pixels", unplugged)
    run_to_end(photon_page, qtbot)
    assert "unplugged" in panel.ui.photonStatus.text()
    assert photon_page.loopback_panel.ui.results.text() and not panel.session.imaging
    assert not errors


def test_stop_and_shutdown_end_the_count(photon_page, qtbot, monkeypatch):
    panel, loop = photon_page.photon_panel, photon_page.loopback_panel
    monkeypatch.setattr(config, "EXPOSURE_MS", 200.0)
    loop.start()
    qtbot.wait(300)
    loop.stop()
    qtbot.waitUntil(lambda: not photon_page.session.busy, timeout=5_000)
    assert "Stopped after" in panel.ui.photonStatus.text() and not panel.session.imaging
    loop.start()
    photon_page.shutdown()
    assert not panel.counting and panel.session.device._pixels is None
