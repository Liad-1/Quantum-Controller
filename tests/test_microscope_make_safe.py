"""Microscope.make_safe(): what closing the app does to the shutter and lamp (no hardware)."""

import pytest

from app.hardware.microscope import Microscope

CLOSE, LAMP_OFF = ("ShutterPort", [65]), ("Lamp", "OnOff", "0")


class FakeCore:
    def __init__(self, loaded, broken=()):
        self.loaded, self.broken, self.sent = loaded, broken, []

    def getLoadedDevices(self):
        return self.loaded

    def _send(self, label, command):
        if label in self.broken:
            raise RuntimeError("no answer")
        self.sent.append(command)

    def writeToSerialPort(self, label, data):
        self._send(label, (label, list(data)))

    def setProperty(self, label, prop, value):
        self._send(label, (label, prop, value))

    def waitForDevice(self, label):
        pass


@pytest.mark.parametrize("loaded, sent", [
    (["ShutterPort", "Lamp"], [CLOSE, LAMP_OFF]),
    (["ShutterPort"], [CLOSE]),  # the microscope is switched off
    (["Lamp"], [LAMP_OFF]),
    ([], [])])
def test_closes_the_shutter_and_turns_the_lamp_off(loaded, sent):
    core = FakeCore(loaded)
    Microscope(core).make_safe()
    assert core.sent == sent


@pytest.mark.parametrize("broken, sent", [("ShutterPort", [LAMP_OFF]), ("Lamp", [CLOSE])])
def test_a_failure_in_one_does_not_skip_the_other(broken, sent):
    core = FakeCore(["ShutterPort", "Lamp"], broken=[broken])
    with pytest.raises(RuntimeError, match=f"{broken}: no answer"):
        Microscope(core).make_safe()
    assert core.sent == sent
