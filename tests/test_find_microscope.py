"""Finding the microscope's COM port by asking (no hardware: a stand-in core)."""

import pytest

import app.hardware.microscope as scope
from app.hardware.ports import Port


@pytest.fixture
def lab(monkeypatch):
    """{port: its answer, None = silent, an error = can't be opened}; .asked: the
    ports that were sent something."""
    class Lab(dict):
        asked, closed = [], []

    lab = Lab()
    lab.asked, lab.closed = [], []

    class Core:
        def __init__(self, port):
            self.port = port

        def setSerialPortCommand(self, port, command, term):
            assert (command, term) == ("rVEN", "\r")
            lab.asked.append(port)

        def getSerialPortAnswer(self, port, term):
            if lab[port] is None:
                raise RuntimeError("Serial command failed. Timeout.")
            return lab[port]

        def unloadAllDevices(self):
            lab.closed.append(self.port)

    def open_port(port, baud, timeout, mm_path=None):
        if isinstance(lab[port], Exception):
            raise lab[port]
        return Core(port)

    monkeypatch.setattr(scope, "serial_core", open_port)
    monkeypatch.setattr(scope, "SHUTTER_PORT", "COM5")
    monkeypatch.setattr(scope, "list_ports",
                        lambda: [Port(name, "", "ACPI") for name in lab])
    return lab


@pytest.mark.parametrize("answer, is_it", [
    ("nVEN1", True), ("aVEN1.02", True), (None, False), ("", False), ("ERROR 1", False),
    ("rVEN", False)])  # the question itself, from a port wired to itself
def test_the_answer(lab, answer, is_it):
    lab["COM1"] = answer
    assert scope.ask_microscope("COM1") == is_it
    assert lab.closed == ["COM1"]


def test_the_ports_are_asked_until_it_answers(lab):
    lab.update({"COM1": RuntimeError("in use"), "COM3": None, "COM5": "nVEN1",
                "COM8": "nVEN1", "COM9": "nVEN1"})
    assert scope.find_microscope() == "COM8"
    assert lab.asked == ["COM3", "COM8"], "never the shutter's, none after it is found"
    assert lab.closed == lab.asked


def test_no_microscope(lab):
    lab["COM1"] = None
    assert scope.find_microscope() == ""
