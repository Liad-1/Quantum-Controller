"""
The Output Test tab on the simulated myDAQ: connect, manual DC, loopback run.
"""

import numpy as np
import pytest
from PySide6.QtCore import Qt

from app.gui.app import make_application
from app.gui.output_test import OutputTestTab
from app.gui.output_test.dc_panel import STEP_V
from app.hardware.mydaq import SIMULATED
from app.plotting.compare import GRID, TIME

RATE = 400


def small_signal():
    """A short ramp (0.1 s): keeps the loopback run quick."""
    ramp = np.linspace(-0.2, 0.2, 40)
    return np.column_stack([ramp, -ramp]), "ramp", "ramp inverted"


@pytest.fixture
def tab(qtbot):
    make_application()
    t = OutputTestTab(get_signal=small_signal, clock_rate=RATE, auto_connect=False)
    qtbot.addWidget(t)
    t.show()
    yield t
    t.shutdown()


def connect_simulated(tab):
    tab.device_panel.ui.device.setCurrentText(SIMULATED)
    assert tab.device_panel.connect()


def test_panels_disabled_until_connected(tab):
    assert not tab.dc_panel.ui.inputs.isEnabled()
    assert not tab.loopback_panel.ui.runButton.isEnabled()
    connect_simulated(tab)
    assert tab.dc_panel.ui.inputs.isEnabled()
    assert tab.loopback_panel.ui.runButton.isEnabled()
    assert tab.device_panel.ui.connectButton.text() == "Disconnect"
    assert not tab.device_panel.ui.device.isEnabled()


def test_disconnect(tab, qtbot):
    connect_simulated(tab)
    qtbot.mouseClick(tab.device_panel.ui.connectButton, Qt.MouseButton.LeftButton)
    assert not tab.session.connected
    assert tab.device_panel.ui.status.text() == "Not connected"


def test_dc_step_go_to_and_zero(tab, qtbot):
    connect_simulated(tab)
    dc = tab.dc_panel
    qtbot.mouseClick(dc.ui.ao0Plus, Qt.MouseButton.LeftButton)
    assert tab.session.device.last_output == pytest.approx((STEP_V[0], 0.0))
    qtbot.mouseClick(dc.ui.ao1Minus, Qt.MouseButton.LeftButton)
    assert tab.session.device.last_output == pytest.approx((STEP_V[0], -STEP_V[1]))

    dc.ui.goX.setText("0.5")
    dc.ui.goY.setText("-0.3")
    qtbot.mouseClick(dc.ui.goButton, Qt.MouseButton.LeftButton)
    assert dc.steps == [5, -3]

    qtbot.mouseClick(dc.ui.zeroButton, Qt.MouseButton.LeftButton)
    assert tab.session.device.last_output == (0.0, 0.0)
    assert dc.ui.errorLabel.text() == ""


def test_dc_go_to_outside_grid_is_refused(tab, qtbot):
    connect_simulated(tab)
    dc = tab.dc_panel
    dc.ui.goX.setText("1000")
    dc.ui.goY.setText("0")
    qtbot.keyClick(dc.ui.goX, Qt.Key.Key_Return)
    assert "outside the scan grid" in dc.ui.errorLabel.text()
    assert tab.session.device.last_output == (0.0, 0.0)


def test_loopback_run_shows_results(tab, qtbot, errors):
    connect_simulated(tab)
    lb = tab.loopback_panel
    next(b for b in lb.view_group.buttons() if b.text() == TIME).click()
    qtbot.mouseClick(lb.ui.runButton, Qt.MouseButton.LeftButton)
    assert tab.session.busy
    assert not tab.dc_panel.ui.inputs.isEnabled()
    assert not any(b.isEnabled() for b in lb.view_group.buttons())

    qtbot.waitUntil(lambda: not tab.session.busy, timeout=30_000)
    assert not errors
    assert lb.ui.runButton.text() == "Run"
    assert lb.ui.results.text(), "the results table is shown"
    assert lb._last is not None
    assert any(b.isEnabled() for b in lb.view_group.buttons())


def test_shutdown_waits_for_a_running_test(tab, qtbot):
    connect_simulated(tab)
    qtbot.mouseClick(tab.loopback_panel.ui.runButton, Qt.MouseButton.LeftButton)
    tab.shutdown()
    assert not tab.session.busy
    assert not tab.session.connected


def test_grid_view_follows_dc_output(tab, qtbot):
    connect_simulated(tab)
    lb = tab.loopback_panel
    assert lb.view() == GRID
    tab.dc_panel.ui.goX.setText("1")
    tab.dc_panel.ui.goY.setText("1")
    tab.dc_panel.go_to()
    qtbot.waitUntil(lambda: "Measured" in lb._grid.ax.get_title(), timeout=2_000)
