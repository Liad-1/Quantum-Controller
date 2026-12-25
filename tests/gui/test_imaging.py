"""
The Imaging page on the simulated myDAQ: manual DC, loopback run.
"""

import time

import numpy as np
import pytest
from PySide6.QtCore import Qt

from app.gui.imaging import ImagingPage
from app.gui.imaging.dc_panel import STEP_V
from app.gui.mydaq import DeviceSession
from app.gui.startup import make_application
from app.hardware.mydaq import SIMULATED

RATE = 400


def small_signal():
    """A short ramp (0.1 s): keeps the loopback run quick."""
    ramp = np.linspace(-0.2, 0.2, 40)
    return np.column_stack([ramp, -ramp]), "ramp", "ramp inverted"


@pytest.fixture
def page(qtbot):
    make_application()
    session = DeviceSession()
    t = ImagingPage(session, get_signal=small_signal, clock_rate=RATE)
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
    assert page.ui.deviceStatus.text() == "myDAQ: simulated (no hardware)"


def test_without_driver_the_panels_are_greyed_out_and_it_says_why(qtbot, driver_problem):
    make_application()
    driver_problem("The NI-DAQmx driver is not installed.")
    t = ImagingPage(DeviceSession(), get_signal=small_signal, clock_rate=RATE)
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
    t = ImagingPage(DeviceSession(), get_signal=small_signal, clock_rate=RATE,
                    simulated=True)
    qtbot.addWidget(t)
    assert "not connected" in t.ui.deviceStatus.text()


def test_dc_step_go_to_and_zero(page, qtbot):
    connect_simulated(page)
    dc = page.dc_panel
    qtbot.mouseClick(dc.ui.xPlus, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == pytest.approx((STEP_V[0], 0.0))
    qtbot.mouseClick(dc.ui.yMinus, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == pytest.approx((STEP_V[0], -STEP_V[1]))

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
    assert page.session.device.last_output == pytest.approx((0.0, STEP_V[0])), "X on ao1"
    dc.ui.goX.setText("-0.2")
    dc.ui.goY.setText("not used")
    dc.go_to()
    assert dc.steps == [-2, 0] and dc.ui.errorLabel.text() == ""

    assert not lb.isEnabled() and not lb.ui.runButton.isEnabled(), "the scan needs X and Y"
    assert lb.ui.results.text() == "The myDAQ has no analog output for Y."
    with_outputs(page, ["ao0", "ao1"])
    assert lb.isEnabled() and lb.ui.runButton.isEnabled() and lb.ui.results.text() == ""


def test_no_channels_greys_out_the_panels(page):
    connect_simulated(page)
    with_outputs(page, [])
    assert not page.dc_panel.ui.inputs.isEnabled()
    assert page.dc_panel.ui.outputStatus.text() == "The myDAQ has no analog output for X or Y."
    assert not page.loopback_panel.isEnabled()
    assert page.loopback_panel.ui.results.text() == "The myDAQ has no analog output for X and Y."


@pytest.mark.parametrize("kind, ports, wires", [
    ("myDAQ", "myDAQ: X: ao0 → ai0, Y: ao1 → ai1",
     "Wiring: AO0 → AI0+, AO1 → AI1+, AGND → AI0− and AI1−"),
    ("mioDAQ", "mioDAQ: X: ao0 → ai6, Y: ao1 → ai7",
     "Wiring: AO0 → AI 6, AO1 → AI 7, AO GND → AI 14 and AI 15"),
])
def test_scan_shows_the_ports_of_the_generator(page, qtbot, kind, ports, wires):
    lb = page.loopback_panel
    assert "Connect a waveform generator" in lb.ui.channels.text()
    page.session.open(SIMULATED, kind)
    assert lb.ui.channels.text() == f"{ports}\n{wires}"
    qtbot.waitUntil(lambda: lb.ui.inputStatus.text().startswith("Inputs now"), timeout=2_000)
    inputs = "X (ai6)" if kind == "mioDAQ" else "X (ai0)"
    assert inputs in lb.ui.inputStatus.text()


def test_grid_follows_dc_output(page, qtbot):
    connect_simulated(page)
    lb = page.loopback_panel
    page.dc_panel.ui.goX.setText("1")
    page.dc_panel.ui.goY.setText("1")
    page.dc_panel.go_to()
    qtbot.waitUntil(lambda: "Measured" in lb._grid.ax.get_title(), timeout=2_000)
