"""The Flipper Mirrors page (Instruments), on simulated mirrors."""

import pytest

import app.gui.flippers.session as session_mod
import app.hardware.flipper as flipper_mod
from app.gui.flippers import FlipperPage
from app.gui.startup import make_application
from app.hardware.flipper import SimulatedMFF

A, B = "37000001", "37000002"


@pytest.fixture
def plugged(monkeypatch):
    """serial -> its simulated device, or an error opening it."""
    devices = {A: SimulatedMFF(), B: SimulatedMFF()}

    def open_mff(serial):
        if isinstance(devices[serial], Exception):
            raise devices[serial]
        return devices[serial]
    monkeypatch.setattr(flipper_mod, "find_flippers", lambda: sorted(devices))
    monkeypatch.setattr(flipper_mod, "open_mff", open_mff)
    monkeypatch.setattr(session_mod, "POLL_MS", 50)
    return devices


@pytest.fixture
def page(qtbot, plugged):
    make_application()
    p = FlipperPage()
    qtbot.addWidget(p)
    p.show()
    yield p
    p.shutdown()


def scan(page, qtbot):
    page.ui.scanButton.click()
    assert not page.ui.scanButton.isEnabled() and "Scanning" in page.ui.status.text()
    qtbot.waitUntil(lambda: not page.session.scanning, timeout=3_000)


def button(page, serial):
    return page.panels[serial].ui.flipButton


def test_lists_every_mirror_with_its_state(page, qtbot, plugged):
    assert page.panels == {} and page.ui.status.text() == "Not scanned yet"
    plugged[B].move_to_state(1)
    scan(page, qtbot)
    qtbot.waitUntil(lambda: button(page, B).text() == "Position 1", timeout=3_000)
    assert list(page.panels) == [A, B] and button(page, A).text() == "Position 0"
    assert button(page, A).icon().cacheKey() != button(page, B).icon().cacheKey()
    assert page.panels[A].title() == f"Flipper mirror {A} (no hardware)"
    assert page.ui.status.text() == f"2 mirrors connected: {A}, {B}"


def test_the_button_flips_only_its_mirror(page, qtbot):
    scan(page, qtbot)
    for position in (1, 0):
        button(page, A).click()
        assert not button(page, A).isEnabled()
        qtbot.waitUntil(lambda: button(page, A).text() == "Moving…", timeout=3_000)
        assert not button(page, A).isEnabled() and button(page, B).isEnabled()
        qtbot.waitUntil(lambda: button(page, A).text() == f"Position {position}", timeout=3_000)
        assert button(page, A).isEnabled() and button(page, B).text() == "Position 0"


def test_a_mirror_flipped_by_hand_shows_up(page, qtbot, plugged):
    scan(page, qtbot)
    plugged[A].move_to_state(1)  # the button on the mirror itself
    qtbot.waitUntil(lambda: button(page, A).text() == "Position 1", timeout=3_000)


def test_scan_again(page, qtbot, plugged):
    scan(page, qtbot)
    del plugged[A]
    plugged[B] = OSError("in use")  # stays connected: not opened again
    scan(page, qtbot)
    assert list(page.panels) == [B] and button(page, B).isEnabled()
    plugged[A] = OSError("in use")
    scan(page, qtbot)
    assert list(page.panels) == [B, A] and page.ui.mirrorsLayout.indexOf(page.panels[A]) == 0
    assert not button(page, A).isEnabled() and "in use" in page.panels[A].ui.now.text()
    assert page.ui.status.text() == f"1 mirror connected: {B}. Not usable: {A}"
    plugged.clear()
    scan(page, qtbot)
    assert page.panels == {} and "No flipper mirror found" in page.ui.status.text()


def test_a_scan_that_fails(page, qtbot, monkeypatch):
    def fail():
        raise OSError("no access")
    monkeypatch.setattr(flipper_mod, "find_flippers", fail)
    scan(page, qtbot)
    assert page.ui.status.text() == "Could not scan: no access"
    assert page.ui.scanButton.isEnabled()


@pytest.mark.parametrize("found", [True, False])
def test_startup_reports_once_each(page, qtbot, plugged, found):
    if not found:
        plugged.clear()
    reports = []
    page.checked.connect(lambda *result: reports.append(result))
    page.ui.scanButton.click()
    page.startup()  # waits for the scan that is running
    qtbot.waitUntil(lambda: bool(reports), timeout=3_000)
    assert len(reports) == 1 and reports[0][0] == found


def test_simulated_mirrors_do_not_count_as_available(qtbot, monkeypatch):
    monkeypatch.setattr(flipper_mod, "find_flippers", lambda: [])
    make_application()
    page = FlipperPage(simulated=True)
    qtbot.addWidget(page)
    with qtbot.waitSignal(page.checked, timeout=3_000) as checked:
        page.startup()
    assert not checked.args[0] and list(page.panels) == ["Simulated 1", "Simulated 2"]
    page.shutdown()


def test_shutdown_frees_mirrors_a_scan_is_still_opening(page, plugged):
    closed = []
    for serial, device in plugged.items():
        device.close = lambda serial=serial: closed.append(serial)
    page.ui.scanButton.click()
    page.shutdown()
    assert sorted(closed) == [A, B]