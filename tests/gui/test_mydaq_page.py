"""
The myDAQ page: connect and disconnect the shared session (simulated myDAQ).
"""

from types import SimpleNamespace

import pytest
from PySide6.QtCore import Qt

from app.gui.app import make_application
from app.gui.mydaq import DeviceSession, MydaqPage
from app.hardware.mydaq import SIMULATED


@pytest.fixture
def page(qtbot):
    make_application()
    p = MydaqPage(DeviceSession(), auto_connect=False, simulated=True)
    qtbot.addWidget(p)
    p.show()
    yield p
    p.shutdown()


def test_connect_and_disconnect(page, qtbot):
    ui = page.device_panel.ui
    ui.device.setCurrentText(SIMULATED)
    qtbot.mouseClick(ui.connectButton, Qt.MouseButton.LeftButton)
    assert page.session.connected
    assert ui.connectButton.text() == "Disconnect"
    assert not ui.device.isEnabled()

    qtbot.mouseClick(ui.connectButton, Qt.MouseButton.LeftButton)
    assert not page.session.connected
    assert ui.status.text() == "Not connected"


@pytest.fixture
def real_page(qtbot, monkeypatch):
    """(page, found): the page without simulated devices, on a PC whose NI
    devices are the list `found`."""
    import app.gui.mydaq.session as session_mod
    import app.hardware.mydaq as mydaq
    make_application()
    found = []
    monkeypatch.setattr(mydaq.System, "local", lambda: SimpleNamespace(devices=found))

    def fail(name):
        raise RuntimeError("in use")
    monkeypatch.setattr(session_mod, "open_device", fail)
    p = MydaqPage(DeviceSession(), auto_connect=False)
    qtbot.addWidget(p)
    return p, found


def test_no_simulated_device_in_normal_mode(real_page):
    page, found = real_page
    panel = page.device_panel
    found.append(SimpleNamespace(name="NI MAX simulated", is_simulated=True))
    panel.auto_connect()
    assert panel.device_names() == []
    assert not page.session.connected
    assert "No myDAQ found" in panel.ui.status.text()
    assert not panel.ui.connectButton.isEnabled()


def test_failed_mydaq_does_not_fall_back_in_normal_mode(real_page):
    page, found = real_page
    panel = page.device_panel
    found.append(SimpleNamespace(name="myDAQ1", is_simulated=False))
    panel.auto_connect()
    assert panel.device_names() == ["myDAQ1"]
    assert not page.session.connected
    assert "Could not open myDAQ1" in panel.ui.status.text()
    assert panel.ui.connectButton.isEnabled(), "can be retried"
