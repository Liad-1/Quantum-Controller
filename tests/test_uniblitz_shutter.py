"""UniblitzShutter: the one-byte VCM-D1 commands it sends (no hardware)."""

import pytest

from app.hardware.microscope import UniblitzShutter


class FakeCore:
    def __init__(self):
        self.sent = []

    def writeToSerialPort(self, port, data):
        self.sent.append((port, list(data)))

    def getDevicePropertyNames(self, label):
        return ["BaudRate"]

    def getProperty(self, label, prop):
        return "9600"


@pytest.mark.parametrize("address, open_byte, close_byte", [
    (None, 64, 65),               # global address
    (0, 128 - 256, 129 - 256),    # local addresses go out as signed chars
    (3, 176 - 256, 177 - 256),
])
def test_open_and_close_bytes(address, open_byte, close_byte):
    core = FakeCore()
    shutter = UniblitzShutter(core, address=address)
    shutter.write(open=True)
    shutter.write(open=False)
    assert core.sent == [("ShutterPort", [open_byte]), ("ShutterPort", [close_byte])]


def test_read_reports_the_last_command():
    shutter = UniblitzShutter(FakeCore())
    assert shutter.read() == {"BaudRate": "9600", "Shutter": "Unknown"}
    shutter.write(open=True)
    assert shutter.read()["Shutter"] == "Open"
    shutter.write(open=False)
    assert shutter.read()["Shutter"] == "Closed"


def test_open_must_be_a_bool():
    core = FakeCore()
    with pytest.raises(TypeError):
        UniblitzShutter(core).write(open=1)
    assert core.sent == []
