"""
The microscope's lamp (app.hardware.microscope.Lamp) on a fake Micro-Manager
core: nothing outside its limits is sent.
"""

import pytest

from app.hardware.microscope import LAMP_VOLTAGE_RANGE, Lamp


class FakeCore:
    """A lamp that records what it is sent. limits: what the adapter reports."""

    def __init__(self, limits=None):
        self.limits, self.sent = limits, []

    def hasPropertyLimits(self, _label, _prop):
        return self.limits is not None

    def getPropertyLowerLimit(self, _label, _prop):
        return self.limits[0]

    def getPropertyUpperLimit(self, _label, _prop):
        return self.limits[1]

    def getAllowedPropertyValues(self, _label, _prop):
        return ("Control Pad", "Microscope")

    def setProperty(self, label, prop, value):
        self.sent.append((label, prop, value))

    def waitForDevice(self, label):
        self.sent.append((label, "wait"))


@pytest.mark.parametrize("limits, voltages", [
    (None, LAMP_VOLTAGE_RANGE),  # the lamp's own, if the adapter reports none
    ((3.0, 9.0), (3.0, 9.0))])
def test_voltages_up_to_the_limits_are_sent(limits, voltages):
    for voltage in voltages:
        core = FakeCore(limits)
        Lamp(core).write(voltage=voltage)
        assert core.sent == [("Lamp", "Voltage", voltage), ("Lamp", "wait")]


@pytest.mark.parametrize("limits, voltage", [
    (None, -0.1), (None, 12.1), ((3.0, 9.0), 2.9), ((3.0, 9.0), 9.1),
    (None, float("nan")), (None, float("inf"))])
def test_voltages_beyond_the_limits_are_refused(limits, voltage):
    core = FakeCore(limits)
    with pytest.raises(ValueError, match="Lamp.Voltage"):
        Lamp(core).write(voltage=voltage)
    assert core.sent == []


@pytest.mark.parametrize("wrong, error", [
    ({"voltage": "5"}, TypeError), ({"voltage": True}, TypeError),
    ({"voltage": 13}, ValueError), ({"control": "Nobody"}, ValueError)])
def test_one_wrong_value_sends_nothing(wrong, error):
    core = FakeCore()
    with pytest.raises(error):
        Lamp(core).write(**{"on": True, "voltage": 5, "control": "Microscope", **wrong})
    assert core.sent == []


@pytest.mark.parametrize("on", [1, 0, "on"])
def test_on_must_be_true_or_false(on):
    core = FakeCore()
    with pytest.raises(TypeError, match="True or False"):
        Lamp(core).write(on=on, voltage=5)
    assert core.sent == []


def test_everything_at_once():
    core = FakeCore()
    Lamp(core).write(on=False, voltage=5, control="Microscope")
    assert core.sent == [("Lamp", "Control", "Microscope"), ("Lamp", "Voltage", 5.0),
                         ("Lamp", "OnOff", "0"), ("Lamp", "wait")], "takes control first"


def test_nothing_to_change_sends_nothing():
    core = FakeCore()
    Lamp(core).write()
    assert core.sent == []
