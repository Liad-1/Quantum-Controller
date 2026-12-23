"""PE4000: the commands it sends and how it reads the replies, on the simulated
unit (no hardware). The replies are the ones the lab's pE-4000 gives."""

import pytest

import app.hardware.coolled as coolled
from app.hardware.coolled import (SIMULATED, Channel, PE4000, SimulatedSerial, open_pe4000,
                                  parse_css)


@pytest.fixture
def unit():
    u = open_pe4000(SIMULATED)
    u.core.sent.clear()
    return u


def test_parse_css():
    assert parse_css("CSSAXF050BSN020") == {"A": Channel(False, False, 50),
                                            "B": Channel(True, True, 20)}


def test_open_checks_the_model_and_sets_a_known_state():
    u = open_pe4000(SIMULATED)
    assert u.model == "pE-4000" and u.versions["XFW_VER"] == "2.0.13"
    sent = u.core.sent
    assert sent[:3] == ["XMODEL", "XVER", "XLIVE=NO"]
    assert "PORT:P=ON" in sent and {"ANAF", "ANBF", "ANCF", "ANDF"} <= set(sent)
    assert "CSSESF000FSF000GSF000HSF000" in sent
    assert u.loaded == {"A": 365, "B": 460, "C": 525, "D": 635}
    assert u.channels["B"] == Channel(True, False, 50)


def test_open_refuses_another_device(monkeypatch):
    class Other(SimulatedSerial):
        def _answer(self, command):
            return ["XMODEL=pE-300white"] if command == "XMODEL" else super()._answer(command)
    monkeypatch.setattr(coolled, "SimulatedSerial", Other)
    with pytest.raises(RuntimeError, match="not a pE-4000"):
        open_pe4000(SIMULATED)


def test_open_without_a_unit_says_what_to_check(monkeypatch):
    monkeypatch.setattr(coolled, "find_ports", lambda: [])
    with pytest.raises(RuntimeError, match="USB driver"):
        open_pe4000()


def test_set_channel_keeps_the_other_settings(unit):
    unit.set_channel("B", level=30)
    unit.set_channel("B", on=True)
    assert unit.core.sent == ["CSSBSF030", "CSSBSN030"]
    assert unit.channels["B"] == Channel(True, True, 30)


def test_turning_on_selects_the_channel(unit):
    unit.set_channel("C", selected=False)
    unit.set_channel("C", on=True)
    assert unit.core.sent == ["CSSCXF050", "CSSCSN050"]


@pytest.mark.parametrize("kwargs, error", [
    ({"level": 101}, ValueError), ({"level": 20.5}, TypeError), ({"level": True}, TypeError)])
def test_bad_intensity_sends_nothing(unit, kwargs, error):
    with pytest.raises(error):
        unit.set_channel("A", **kwargs)
    assert unit.core.sent == []


def test_bad_channel_sends_nothing(unit):
    for bad in ("E", "AB", ""):
        with pytest.raises(ValueError):
            unit.set_channel(bad, on=True)
    with pytest.raises(ValueError):
        unit.set_outputs({"A": (True, 10)})
    assert unit.core.sent == []


def test_all_on_switches_only_selected_channels(unit):
    unit.set_channel("B", selected=False)
    unit.all_on()
    assert [unit.channels[ch].on for ch in "ABCD"] == [True, False, True, True]
    unit.all_off()
    assert not any(c.on for c in unit.channels.values())


def test_brighter_and_dimmer_track_the_levels(unit):
    unit.brighter()
    assert unit.core.sent == ["CS+"]
    assert {c.level for c in unit.channels.values()} == {51}
    unit.dimmer()
    assert {c.level for c in unit.channels.values()} == {50}


def test_load(unit):
    unit.load(470)
    assert unit.core.sent == ["LOAD:470"] and unit.loaded["B"] == 470
    with pytest.raises(ValueError, match="no 480 nm"):
        unit.load(480)


def test_analogue_outputs_and_pod_are_remembered(unit):
    unit.set_analogue("C", True)
    unit.set_outputs({"F": (True, 75)})
    unit.lock_pod(True)
    assert unit.core.sent == ["ANCN", "CSSFSN075", "PORT:P=OFF"]
    assert unit.analogue["C"] and unit.pod_locked
    assert unit.outputs["F"] == Channel(True, True, 75)


def test_a_reply_that_never_comes_times_out(monkeypatch):
    monkeypatch.setattr(coolled, "REPLY_TIMEOUT_S", 0.05)
    u = PE4000(SimulatedSerial(), SIMULATED)
    u.core._replies.clear()
    u.core._answer = lambda command: []
    with pytest.raises(TimeoutError, match="LOAD:470"):
        u.load(470)


def test_a_slow_reply_is_waited_for(monkeypatch):
    """LOAD answers only once the LED is in place (up to ~2 s): reads that time
    out before it must not end the wait."""
    core = SimulatedSerial()
    core._replies.clear()
    u = PE4000(core, SIMULATED)
    silent = iter([None, None, None])  # three reads time out first

    def slow_reply(port, term):
        if next(silent, "go") is None:
            raise RuntimeError("Serial answer timed out")
        return SimulatedSerial.getSerialPortAnswer(core, port, term)
    core.getSerialPortAnswer = slow_reply
    u.load(550)
    assert u.loaded["C"] == 550


def test_shut_down_turns_everything_off(unit):
    unit.set_channel("A", on=True)
    unit.shut_down()
    assert unit.core.sent[-3:] == ["CSF", "CSSESF000FSF000GSF000HSF000", "PORT:P=ON"]
    assert not unit.channels["A"].on
