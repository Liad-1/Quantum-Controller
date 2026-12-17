"""
Focus moves (app.hardware.microscope.Focus) on a fake Micro-Manager core.
"""

import pytest

from app.hardware.microscope import Focus


class FakeCore:
    """A focus drive that records its moves and has no limits of its own."""

    def __init__(self, position):
        self.position = position
        self.moves = []

    def getPosition(self, _label):
        return self.position

    def setPosition(self, _label, position):
        self.position = position
        self.moves.append(position)

    def hasPropertyLimits(self, _label, _prop):
        return False

    def getDevicePropertyNames(self, _label):
        return []

    def waitForDevice(self, _label):
        pass


def test_move_by_starts_from_the_real_position():
    core = FakeCore(100.0)
    focus = Focus(core)
    assert focus.read()["Position_um"] == 100.0
    core.position = 250.0  # moved by hand since the last read
    focus.write(move_by=-1.5)
    assert core.moves == [248.5]


def test_move_by_stays_within_the_safety_limit():
    core = FakeCore(99.5)
    focus = Focus(core, z_range=(0, 100))
    with pytest.raises(ValueError, match="outside"):
        focus.write(move_by=1)
    assert core.moves == []
    focus.write(move_by=0.5)
    assert core.moves == [100.0]


@pytest.mark.parametrize("kwargs", [{"move_by": float("nan")}, {"move_by": float("inf")},
                                    {"position": float("nan")},
                                    {"position": 1.0, "move_by": 1.0}])
def test_bad_moves_are_refused(kwargs):
    core = FakeCore(10.0)
    with pytest.raises(ValueError):
        Focus(core).write(**kwargs)
    assert core.moves == []
