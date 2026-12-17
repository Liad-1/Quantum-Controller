"""
The Imaging page on the simulated myDAQ: manual DC, loopback run.
"""

import numpy as np
import pytest
from PySide6.QtCore import Qt

from app.gui.app import make_application
from app.gui.imaging import ImagingPage
from app.gui.imaging.dc_panel import STEP_V
from app.gui.mydaq import DeviceSession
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


def test_dc_step_go_to_and_zero(page, qtbot):
    connect_simulated(page)
    dc = page.dc_panel
    qtbot.mouseClick(dc.ui.ao0Plus, Qt.MouseButton.LeftButton)
    assert page.session.device.last_output == pytest.approx((STEP_V[0], 0.0))
    qtbot.mouseClick(dc.ui.ao1Minus, Qt.MouseButton.LeftButton)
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


def test_shutdown_waits_for_a_running_test(page, qtbot):
    connect_simulated(page)
    qtbot.mouseClick(page.loopback_panel.ui.runButton, Qt.MouseButton.LeftButton)
    page.shutdown()
    assert not page.session.busy


def test_grid_follows_dc_output(page, qtbot):
    connect_simulated(page)
    lb = page.loopback_panel
    page.dc_panel.ui.goX.setText("1")
    page.dc_panel.ui.goY.setText("1")
    page.dc_panel.go_to()
    qtbot.waitUntil(lambda: "Measured" in lb._grid.ax.get_title(), timeout=2_000)
