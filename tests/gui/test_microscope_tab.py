"""
The Microscope page without a microscope: layout, greyed-out panels, and the
session's background calls (Worker).
"""

import threading

import pytest

from app.gui.microscope import MicroscopeTab
from app.gui.microscope.session import ScopeSession
from app.gui.startup import make_application


@pytest.fixture
def tab(qtbot):
    make_application()
    t = MicroscopeTab()
    qtbot.addWidget(t)
    t.show()
    return t


def test_tab_builds_disconnected(tab):
    assert not tab.session.connected
    assert tab.connect_panel.ui.connectButton.text() == "Connect"
    assert tab.connect_panel.ui.connectButton.isEnabled()


def test_write_panels_disabled_while_disconnected(tab):
    from app.gui.microscope.focus_panel import FocusPanel
    from app.gui.microscope.lamp_panel import LampPanel
    from app.gui.microscope.properties_panel import PropertiesPanel
    focus = tab.findChild(FocusPanel)
    lamp = tab.findChild(LampPanel)
    props = tab.findChild(PropertiesPanel)
    assert not focus.ui.moveButton.isEnabled()
    assert not lamp.ui.onButton.isEnabled()
    assert lamp.ui.now.text() == "Not connected."
    assert props.table is None and not props.ui.readButton.isEnabled()


def test_connect_failure_is_reported(tab, qtbot, monkeypatch):
    import app.gui.microscope.session as session_mod

    def no_mm(_path):
        raise FileNotFoundError("Micro-Manager install not found")
    monkeypatch.setattr(session_mod, "find_mm", no_mm)
    tab.connect_panel.connect()
    status = tab.connect_panel.ui.status
    assert "Could not connect" in status.text()
    assert status.property("status") == "warn"


def test_session_run_calls_back_on_the_gui_thread(qtbot):
    make_application()
    session = ScopeSession()
    gui_thread = threading.get_ident()
    seen = []
    assert session.run(lambda: 42, lambda result: seen.append((result, threading.get_ident())))
    assert session.busy
    assert not session.run(lambda: 0), "a second call is refused while busy"
    qtbot.waitUntil(lambda: not session.busy, timeout=2_000)
    assert seen == [(42, gui_thread)]


def test_session_run_reports_errors(qtbot):
    make_application()
    session = ScopeSession()
    errors = []

    def boom():
        raise RuntimeError("device stuck")
    session.run(boom, on_error=errors.append)
    qtbot.waitUntil(lambda: not session.busy, timeout=2_000)
    assert [str(e) for e in errors] == ["device stuck"]


def test_session_wait_abandons_the_callback(qtbot):
    make_application()
    session = ScopeSession()
    release = threading.Event()
    seen = []
    session.run(lambda: release.wait(5), seen.append)
    release.set()
    session.wait()
    assert not session.busy
    qtbot.wait(50)  # let the queued finished signal arrive
    assert seen == [], "a call waited for on shutdown does not call back"


@pytest.mark.parametrize("failed, available", [({}, True), ({"Lamp": "stuck"}, True),
                                               ({"HUB": "no answer"}, False)])
def test_startup_needs_the_hub(tab, qtbot, monkeypatch, failed, available):
    """A switched-off microscope still "connects", without its hub."""
    from types import SimpleNamespace

    from app.hardware.microscope import TE2000Hub
    failed = {TE2000Hub.label if k == "HUB" else k: v for k, v in failed.items()}

    def fake_open(on_done, _on_error, port=None):
        tab.session.scope = SimpleNamespace(instruments={}, port="COM4")
        tab.session.failed = failed
        on_done()
    monkeypatch.setattr(tab.session, "open", fake_open)
    with qtbot.waitSignal(tab.checked) as blocker:
        tab.startup()
    tab.session.scope = None
    assert blocker.args[0] is available


@pytest.mark.parametrize("failed, enabled", [({}, True), ({"Lamp": "its hub TE2000 failed to load"}, False)])
def test_lamp_greyed_out_when_it_failed_to_load(tab, failed, enabled):
    """With the hub off, Lamp is in failed and its buttons would do nothing."""
    from types import SimpleNamespace

    from app.gui.microscope.lamp_panel import LampPanel
    lamp = tab.findChild(LampPanel)
    tab.session.scope = SimpleNamespace(instruments={})
    tab.session.failed = failed
    tab.session.notify()
    try:
        for widget in (lamp.ui.onButton, lamp.ui.offButton, lamp.ui.voltage,
                       lamp.ui.voltageSet, lamp.ui.control, lamp.ui.controlSet):
            assert widget.isEnabled() is enabled
    finally:
        tab.session.scope, tab.session.failed = None, {}


@pytest.mark.parametrize("state, opens", [("Unknown", False), ("Open", False), ("Closed", True)])
def test_shutter_button_shows_the_state_and_switches_it(tab, monkeypatch, state, opens):
    from types import SimpleNamespace

    from app.gui.microscope.mm_widgets._icons import icon
    from app.gui.microscope.shutter_panel import ICONS, ShutterPanel
    panel, writes = tab.findChild(ShutterPanel), []
    button = panel.ui.shutterButton
    assert panel.ui.now.text() == "Not connected." and not button.isEnabled()
    monkeypatch.setattr(tab.session, "write",
                        lambda label, /, **kwargs: writes.append((label, kwargs)))
    tab.session.scope = SimpleNamespace(instruments={})
    tab.session.values = {"ShutterPort": {"Shutter": state}}
    try:
        tab.session.notify()
        assert button.isEnabled() and button.text() == state
        assert button.icon().cacheKey() == icon(ICONS[state]).cacheKey()
        button.click()
    finally:
        tab.session.scope, tab.session.values = None, {}
    assert writes == [("ShutterPort", {"open": opens})]


class FakeScope:
    def __init__(self, calls, error=None):
        self.calls, self.error, self.failed = calls, error, {}

    def make_safe(self):
        self.calls.append("safe")
        if self.error:
            raise self.error


@pytest.fixture
def loaded_core(monkeypatch):
    """The session's core, with devices loaded; the calls made."""
    from types import SimpleNamespace

    import app.gui.microscope.session as session_mod
    calls = []
    monkeypatch.setattr(session_mod, "unload_all", lambda core: calls.append("unload"))
    return SimpleNamespace(getLoadedDevices=lambda: ["Core", "ShutterPort"]), calls


def test_closing_makes_the_microscope_safe_before_unloading(tab, loaded_core):
    tab.session.core, calls = loaded_core
    tab.session.scope = FakeScope(calls)
    tab.shutdown()
    assert calls == ["safe", "unload"] and not tab.session.connected


def test_closing_unloads_even_if_making_safe_fails(tab, loaded_core):
    tab.session.core, calls = loaded_core
    tab.session.scope = FakeScope(calls, RuntimeError("no answer"))
    with pytest.raises(RuntimeError, match="no answer"):
        tab.shutdown()
    assert calls == ["safe", "unload"]


def test_closing_while_connecting_makes_it_safe_too(tab, loaded_core):
    tab.session.core, calls = loaded_core
    scope = FakeScope(calls)
    tab.session.run(lambda: (scope, {}, {}))
    tab.shutdown()
    assert calls == ["safe", "unload"]


def test_disconnecting_leaves_the_shutter_and_lamp_alone(tab, loaded_core):
    tab.session.core, calls = loaded_core
    tab.session.scope = FakeScope(calls)
    tab.connect_panel.disconnect()
    assert calls == ["unload"]


@pytest.mark.parametrize("button, amount", [("jogPlus", 2.5), ("jogMinus", -2.5)])
def test_jog_is_relative(tab, monkeypatch, button, amount):
    """The jog leaves finding the start position to Focus.write(), because the
    position shown may be out of date."""
    from app.gui.microscope.focus_panel import FocusPanel
    panel, writes = tab.findChild(FocusPanel), []
    monkeypatch.setattr(tab.session, "write",
                        lambda label, /, **kwargs: writes.append((label, kwargs)))
    panel.ui.jog.setText("2.5")
    getattr(panel.ui, button).setEnabled(True)  # greyed out while disconnected
    getattr(panel.ui, button).click()
    assert writes == [("Focus", {"move_by": amount})]
