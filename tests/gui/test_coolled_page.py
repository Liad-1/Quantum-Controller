"""
The CoolLED pE-4000 page (Instruments > Light Source) on the simulated unit:
every control sends its command, and the panels follow the unit's state.
"""

import pytest
from PySide6.QtCore import Qt

import app.gui.coolled.session as session_mod
from app.gui.coolled import CoolLEDPage
from app.gui.startup import make_application
from app.hardware.coolled import SIMULATED, Channel


@pytest.fixture
def page(qtbot, monkeypatch):
    # No background reads in the middle of a test's commands (tests call read())
    monkeypatch.setattr(session_mod, "POLL_MS", 10_000_000)
    make_application()
    monkeypatch.setattr(session_mod, "find_ports", lambda: [SIMULATED])
    p = CoolLEDPage()
    qtbot.addWidget(p)
    p.connect_panel.refresh()
    p.show()
    yield p
    p.shutdown()


def connect(page, qtbot):
    page.connect_panel.connect()
    qtbot.waitUntil(lambda: page.session.connected and not page.session.busy, timeout=3_000)
    page.session.unit.core.sent.clear()
    return page.session.unit


def settle(page, qtbot):
    """Wait for every queued command to run."""
    qtbot.waitUntil(lambda: not page.session.busy and not page.session._queue, timeout=3_000)


def test_panels_are_greyed_out_until_connected(page, qtbot):
    a = page.channel_panels["A"].ui
    assert not a.onButton.isEnabled() and not page.all_panel.ui.allOnButton.isEnabled()
    assert page.connect_panel.ui.connectButton.isEnabled(), "a unit was found"
    connect(page, qtbot)
    assert a.onButton.isEnabled() and page.outputs_panel.ui.ttlE.isEnabled()
    assert "Connected: pE-4000" in page.connect_panel.ui.status.text()
    assert "firmware 2.0.13" in page.unit_panel.ui.info.text()
    assert page.channel_panels["B"].ui.now.text() == "Now: 460 nm, off, 50%, selected"
    page.connect_panel.disconnect()
    assert not page.session.connected and not a.onButton.isEnabled()


def test_refresh_finds_a_unit_plugged_in_later(page, monkeypatch):
    ui = page.connect_panel.ui
    monkeypatch.setattr(session_mod, "find_ports", lambda: [])
    ui.refreshButton.click()
    assert ui.device.count() == 0 and not ui.connectButton.isEnabled()
    monkeypatch.setattr(session_mod, "find_ports", lambda: ["COM13"])
    ui.refreshButton.click()
    assert ui.device.currentText() == "COM13" and ui.connectButton.isEnabled()


def test_channel_buttons(page, qtbot, errors):
    unit = connect(page, qtbot)
    ui = page.channel_panels["C"].ui
    ui.onButton.click()
    ui.level.setValue(30)
    ui.offButton.click()
    ui.selected.click()  # untick: no longer switched by the all-selected buttons
    ui.analogue.click()
    settle(page, qtbot)
    assert unit.core.sent == ["CSSCSN050", "CSSCSN030", "CSSCSF030", "CSSCXF030", "ANCN"]
    assert ui.now.text() == "Now: 525 nm, off, set by the analogue input, not selected"
    assert not ui.selected.isChecked() and ui.analogue.isChecked()
    assert not errors


def test_use_this_led_loads_the_chosen_wavelength(page, qtbot):
    unit = connect(page, qtbot)
    ui = page.channel_panels["D"].ui
    assert [ui.wavelength.itemText(i) for i in range(4)] == [
        "635 nm", "660 nm", "740 nm (near-IR, invisible)", "770 nm (near-IR, invisible)"]
    ui.wavelength.setCurrentIndex(1)
    page.session.read()  # a poll before Use this LED keeps the choice
    settle(page, qtbot)
    assert ui.wavelength.currentData() == 660
    ui.loadButton.click()
    settle(page, qtbot)
    assert "LOAD:660" in unit.core.sent and unit.loaded["D"] == 660
    assert ui.now.text().startswith("Now: 660 nm")


def test_slider_sends_on_release_only(page, qtbot):
    unit = connect(page, qtbot)
    slider = page.channel_panels["A"].ui.levelSlider
    slider.setSliderDown(True)
    slider.setSliderPosition(70)  # dragging: shown, not sent
    assert page.channel_panels["A"].ui.level.value() == 70
    assert unit.core.sent == []
    slider.setSliderDown(False)  # released
    settle(page, qtbot)
    assert unit.core.sent == ["CSSASF070"]


def test_all_channel_buttons(page, qtbot):
    unit = connect(page, qtbot)
    ui = page.all_panel.ui
    for button in (ui.allOnButton, ui.brighterButton, ui.dimmerButton, ui.allOffButton):
        button.click()
    settle(page, qtbot)
    assert unit.core.sent == ["CSN", "CS+", "CS-", "CSF"]


def test_outputs(page, qtbot):
    unit = connect(page, qtbot)
    ui = page.outputs_panel.ui
    ui.ttlG.click()
    ui.voltsG.setValue(2.5)
    settle(page, qtbot)
    assert unit.core.sent == ["CSSGSN000", "CSSGSN025"]
    assert unit.outputs["G"].level == 25


def test_pod_lock_and_read_now(page, qtbot):
    unit = connect(page, qtbot)
    page.unit_panel.ui.lockPod.click()
    qtbot.mouseClick(page.unit_panel.ui.readButton, Qt.MouseButton.LeftButton)
    settle(page, qtbot)
    assert unit.core.sent == ["PORT:P=OFF", "CSS?", "LAMS"]
    assert page.unit_panel.ui.lockPod.isChecked()


def test_the_pod_changing_the_unit_shows_up(page, qtbot):
    """A change made on the unit itself (its Control Pod) appears after a read."""
    unit = connect(page, qtbot)
    unit.core.channels["A"] = Channel(True, True, 80)
    page.session.read()
    settle(page, qtbot)
    ui = page.channel_panels["A"].ui
    assert ui.level.value() == 80 and ui.levelSlider.value() == 80
    assert "ON, 80%" in ui.now.text()


def test_a_failed_command_is_shown(page, qtbot, errors):
    connect(page, qtbot)
    page.session.do("load", 480)
    settle(page, qtbot)
    assert errors and errors[0][0] == "Invalid input" and "480" in errors[0][1]


def test_shutdown_turns_the_leds_off(page, qtbot):
    unit = connect(page, qtbot)
    page.channel_panels["B"].ui.onButton.click()
    page.shutdown()
    assert not page.session.connected
    assert unit.core.sent[-3:] == ["CSF", "CSSESF000FSF000GSF000HSF000", "PORT:P=ON"]
    assert not unit.core.channels["B"].on


def test_no_unit_found(page, monkeypatch):
    monkeypatch.setattr(session_mod, "find_ports", lambda: [])
    finished = []
    page.connect_panel.auto_connect(lambda: finished.append(True))
    assert finished and not page.session.connected
    assert "No pE-4000 found" in page.connect_panel.ui.status.text()
