"""
The Time Tagger page on the simulated tagger, and the real driver's calls on a
fake Swabian library.
"""

import threading
from unittest.mock import MagicMock

import numpy as np
import pytest
from PySide6.QtCore import Qt

import app.gui.timetagger.session as session_mod
import app.hardware.timetagger as tagger_mod
from app import config
from app.gui.startup import make_application
from app.gui.timetagger import TimeTaggerPage
from app.hardware.timetagger import SIMULATED, SimulatedTagger, TimeTaggerDevice


@pytest.fixture
def page(qtbot):
    make_application()
    p = TimeTaggerPage()
    qtbot.addWidget(p)
    p.connect_panel._set_serials([SIMULATED])  # as if the search had found it
    p.show()
    yield p
    p.shutdown()


def connect(page, qtbot):
    page.connect_panel.connect()
    qtbot.waitUntil(lambda: page.session.connected and not page.session.busy, timeout=2_000)


def test_connect_and_disconnect(page, qtbot):
    assert not page.settings_panel.isEnabled()
    assert not page.counts_panel.ui.startButton.isEnabled()
    connect(page, qtbot)
    assert page.settings_panel.isEnabled()
    assert page.settings_panel.ui.channel.count() == 8
    assert "Connected: Simulated Time Tagger" in page.connect_panel.ui.status.text()
    page.connect_panel.disconnect()
    assert not page.session.connected
    assert not page.settings_panel.isEnabled()


def test_settings_are_per_channel(page, qtbot, errors, monkeypatch):
    monkeypatch.setattr(config, "PULSE_CHANNEL", 8)  # not one of those used here
    connect(page, qtbot)
    ui, device = page.settings_panel.ui, page.session.device
    ui.trigger.setText("1.25")
    qtbot.keyClick(ui.trigger, Qt.Key.Key_Return)
    ui.testSignal.click()
    assert device.trigger_level(1) == 1.25 and device.test_signal(1)

    ui.channel.setCurrentIndex(1)
    ui.channel.activated.emit(1)
    assert ui.trigger.text() == "0.5" and not ui.testSignal.isChecked()
    assert not errors

    ui.trigger.setText("99")
    qtbot.keyClick(ui.trigger, Qt.Key.Key_Return)
    assert errors[-1][0] == "Invalid input"
    assert ui.trigger.text() == "0.5", "shows the level still in use"


def test_pulse_channel_gets_its_trigger_level(page, qtbot, monkeypatch):
    monkeypatch.setattr(config, "PULSE_CHANNEL", 8)
    connect(page, qtbot)
    device = page.session.device
    assert device.trigger_level(8) == config.PULSE_TRIGGER_V == 1.25
    assert device.trigger_level(1) == 0.5, "the others keep the tagger's own"


def test_live_counts(page, qtbot, errors):
    connect(page, qtbot)
    counts = page.counts_panel
    qtbot.mouseClick(counts.ui.startButton, Qt.MouseButton.LeftButton)
    assert counts.running and not counts.ui.inputs.isEnabled()
    qtbot.waitUntil(lambda: len(counts.lines[0].get_ydata()) == 1000
                    and counts.lines[0].get_ydata().max() > 0, timeout=3_000)
    page.connect_panel.disconnect()
    assert not counts.running, "disconnecting stops the count"
    assert not errors


def test_counts_the_settings_channel(page, qtbot):
    connect(page, qtbot)
    page.settings_panel.ui.channel.setCurrentText("3")
    page.counts_panel.start()
    assert page.session.device._channels == [3]
    page.counts_panel.stop()


def choose_second(page, text):
    combo = page.settings_panel.ui.secondChannel
    combo.setCurrentText(text)
    combo.activated.emit(combo.currentIndex())


def test_two_channels_one_under_the_other(page, qtbot, errors):
    connect(page, qtbot)
    counts, device = page.counts_panel, page.session.device
    device.set_test_signal(4, True)
    assert len(counts.axes) == 1, "off by default"
    choose_second(page, "4")
    top, bottom = counts.axes
    assert top.get_position().y0 > bottom.get_position().y1
    counts.start()
    assert device._channels == [1, 4]
    qtbot.waitUntil(lambda: all(line.get_ydata().size and line.get_ydata().max() > 0
                                for line in counts.lines), timeout=3_000)
    assert "Channel 1:" in top.get_title() and "Channel 4:" in bottom.get_title()
    assert counts.lines[1].get_ydata().max() > 10 * counts.lines[0].get_ydata().max()
    counts.stop()
    choose_second(page, "Off")
    assert len(counts.axes) == len(counts.figure.axes) == 1
    counts.start()
    assert device._channels == [1]
    assert not errors


def test_second_channel_must_differ(page, qtbot, errors):
    connect(page, qtbot)
    choose_second(page, "1")
    page.counts_panel.start()
    assert errors[-1][0] == "Invalid input"
    assert not page.counts_panel.running


def test_reconnecting_turns_the_second_channel_off(page, qtbot, errors):
    connect(page, qtbot)
    choose_second(page, "2")
    page.connect_panel.disconnect()
    assert page.settings_panel.ui.secondChannel.count() == 1
    connect(page, qtbot)
    assert page.settings_panel.ui.secondChannel.count() == 9
    page.counts_panel.start()
    assert page.session.device._channels == [1] and len(page.counts_panel.axes) == 1
    assert not errors


def test_everything_but_stop_is_greyed_while_counting(page, qtbot):
    connect(page, qtbot)
    connect_ui, counts_ui = page.connect_panel.ui, page.counts_panel.ui
    page.counts_panel.start()
    assert not page.settings_panel.isEnabled()
    assert not counts_ui.inputs.isEnabled()
    assert not connect_ui.connectButton.isEnabled()
    assert not connect_ui.device.isEnabled() and not connect_ui.refreshButton.isEnabled()
    assert counts_ui.startButton.isEnabled() and counts_ui.startButton.text() == "Stop"

    qtbot.mouseClick(counts_ui.startButton, Qt.MouseButton.LeftButton)
    assert page.settings_panel.isEnabled() and counts_ui.inputs.isEnabled()
    assert connect_ui.connectButton.isEnabled()


@pytest.mark.parametrize("binwidth, window", [("abc", "10"), ("0", "10"), ("10", "nan"),
                                              ("0.0001", "10")])
def test_bad_count_settings_are_refused(page, qtbot, errors, binwidth, window):
    connect(page, qtbot)
    page.counts_panel.ui.binwidth.setText(binwidth)
    page.counts_panel.ui.window.setText(window)
    page.counts_panel.start()
    assert errors[-1][0] == "Invalid input"
    assert not page.counts_panel.running


def test_count_error_is_shown_once(page, qtbot, errors, monkeypatch):
    connect(page, qtbot)
    page.counts_panel.start()

    def unplugged():
        raise RuntimeError("unplugged")
    monkeypatch.setattr(page.session.device, "counts", unplugged)
    qtbot.wait(350)
    assert [text for _, text in errors] == ["unplugged"]
    assert not page.counts_panel.running


@pytest.mark.parametrize("installed, message", [
    (False, "pip install"), (True, "could not be loaded")])
def test_missing_library_is_explained(page, qtbot, monkeypatch, installed, message):
    monkeypatch.setattr(tagger_mod, "INSTALLED", installed)
    monkeypatch.setattr(tagger_mod, "TimeTagger", None)  # as if the import failed
    monkeypatch.setattr(tagger_mod, "_import_error", ImportError("No module named 'Swabian'"))
    page.connect_panel.auto_connect()
    qtbot.waitUntil(lambda: not page.session.busy, timeout=2_000)
    assert message in page.connect_panel.ui.status.text()
    assert not page.session.connected
    assert page.connect_panel.ui.refreshButton.isEnabled(), "can be retried"


def test_no_tagger_found(qtbot, monkeypatch):
    make_application()
    page = TimeTaggerPage()
    qtbot.addWidget(page)
    ui = page.connect_panel.ui
    assert ui.device.count() == 0 and not ui.connectButton.isEnabled()
    monkeypatch.setattr(session_mod, "list_taggers", lambda: [])
    page.connect_panel.refresh()
    qtbot.waitUntil(lambda: not page.session.busy, timeout=2_000)
    assert ui.device.count() == 0 and not ui.connectButton.isEnabled()
    assert "No Time Tagger found" in ui.status.text()
    assert ui.refreshButton.isEnabled()


def test_auto_connect_opens_a_found_tagger_only(page, qtbot, monkeypatch):
    opened = []

    def fake_open(serial):
        opened.append(serial)
        return SimulatedTagger()
    monkeypatch.setattr(session_mod, "open_tagger", fake_open)
    monkeypatch.setattr(session_mod, "list_taggers", lambda: [])
    page.connect_panel.auto_connect()
    qtbot.waitUntil(lambda: not page.session.busy, timeout=2_000)
    assert opened == []
    monkeypatch.setattr(session_mod, "list_taggers", lambda: ["1234"])
    page.connect_panel.auto_connect()
    qtbot.waitUntil(lambda: page.session.connected, timeout=2_000)
    assert opened == ["1234"]


def test_shutdown_while_connecting_frees_the_tagger(page, monkeypatch):
    release, device = threading.Event(), MagicMock()

    def slow_open(_serial):
        release.wait(5)
        return device
    monkeypatch.setattr(session_mod, "open_tagger", slow_open)
    page.connect_panel.connect()
    release.set()
    page.shutdown()
    device.close.assert_called_once()
    assert not page.session.connected


def test_real_driver_calls(monkeypatch):
    lib = MagicMock()
    tagger = lib.createTimeTagger.return_value
    tagger.getChannelList.return_value = [1, 2, -1, -2]
    tagger.getTriggerLevelRange.return_value = (-2.5, 2.5)
    counter = lib.Counter.return_value
    counter.getIndex.return_value = np.array([0, 10e9, 20e9])
    counter.getData.return_value = np.array([[0, 5, 10], [10, 0, 5]])
    monkeypatch.setattr(tagger_mod, "TimeTagger", lib)

    device = TimeTaggerDevice("1234")
    assert device.channels == [1, 2]
    with pytest.raises(ValueError):
        device.set_trigger_level(1, 3)
    tagger.setTriggerLevel.assert_not_called()
    device.set_trigger_level(1, 1.25)
    tagger.getTriggerLevelRange.assert_called_with(1)
    tagger.setTriggerLevel.assert_called_once_with(1, 1.25)
    device.set_test_signal(2, True)
    device.start_counts([1, 2], binwidth_ms=10, window_s=0.03)
    lib.Counter.assert_called_once_with(tagger, channels=[1, 2], binwidth=10_000_000_000, n_values=3)
    t, rates = device.counts()
    assert t == pytest.approx([-0.02, -0.01, 0])
    assert rates == pytest.approx(np.array([[0, 500, 1000], [1000, 0, 500]]))

    device.close()
    counter.stop.assert_called_once()
    tagger.setTestSignal.assert_called_with(2, False)
    lib.freeTimeTagger.assert_called_once_with(tagger)


def test_settings_are_locked_while_imaging_counts(page, qtbot):
    connect(page, qtbot)
    page.session.set_imaging(True)
    assert not page.settings_panel.isEnabled()
    assert not page.connect_panel.ui.connectButton.isEnabled()
    page.session.set_imaging(False)
    assert page.settings_panel.isEnabled()
    assert page.connect_panel.ui.connectButton.isEnabled()


def test_pixels_are_counted_from_each_pulse_on(monkeypatch):
    lib = MagicMock()
    monkeypatch.setattr(tagger_mod, "TimeTagger", lib)
    monkeypatch.setattr(tagger_mod, "INSTALLED", True)
    device = TimeTaggerDevice("123")
    hardware, counter = device._tagger, lib.GatedCounter.return_value
    with pytest.raises(RuntimeError):
        device.pixels()
    device.start_pixels(3, 5, np.arange(4) * 0.0025, 0.0025)
    begin = lib.GatedChannel.return_value.getChannel.return_value
    assert [c.args for c in lib.DelayedChannel.call_args_list] == [
        (hardware, 5, 1_000), (hardware, 5, 1_250_000_000),  # further edges ignored: 50 %
        (hardware, begin, 2_475_000_000)]                    # counted: 99 %, in ps
    lib.GatedCounter.assert_called_once_with(
        hardware, click_channels=[3], begin_channel=begin,
        end_channel=lib.DelayedChannel.return_value.getChannel.return_value, n_values=4)
    counter.getBinWidths.return_value = np.array([9, 9, 0, 0])
    counter.getData.return_value = np.array([[4, 6, 1, 0]])
    counter.getIndex.return_value = np.array([0, 2_500_000_000, 0, 0])
    counts, done = device.pixels()
    assert list(counts[:done]) == [4, 6]
    assert device.pixel_times()[1] == pytest.approx(0.0025)
    synced = hardware.sync.call_count
    device.pixels(last=True)
    assert hardware.sync.call_count == synced + 1
    device.stop_pixels()
    counter.stop.assert_called_once()
