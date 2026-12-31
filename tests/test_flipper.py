"""The flipper mirrors' driver (app/hardware/flipper.py), on simulated mirrors."""

import subprocess
import sys
from pathlib import Path

import pytest

import app.hardware.flipper as flipper_mod
from app.hardware.flipper import FlipperMirrors, SimulatedMFF, find_flippers
from app.hardware.ports import Port

A, B = "37000001", "37000002"


@pytest.fixture
def rig(monkeypatch):
    """rig.plugged: serial -> its simulated device, or an error opening it."""
    class Rig:
        plugged = {A: SimulatedMFF(), B: SimulatedMFF()}
        now = 100.0
        opened = []
        closed = []
    rig = Rig()
    rig.opened, rig.closed = [], []

    def open_mff(serial):
        device = rig.plugged[serial]
        if isinstance(device, Exception):
            raise device
        rig.opened.append(serial)
        device.close = lambda: rig.closed.append(serial)
        return device
    monkeypatch.setattr(flipper_mod, "find_flippers", lambda: sorted(rig.plugged))
    monkeypatch.setattr(flipper_mod, "open_mff", open_mff)
    monkeypatch.setattr(flipper_mod.time, "monotonic", lambda: rig.now)
    return rig


def test_finds_only_flippers_each_once(monkeypatch):
    ids = [rf"USB\VID_0403&PID_FAF0\{B}", rf"USB\VID_0403&PID_FAF0\{A}",
           rf"FTDIBUS\VID_0403+PID_FAF0+{A}A\0000",  # its driver set to give a COM port
           r"USB\VID_0403&PID_FAF0\27000001",        # another Thorlabs controller
           r"USB\VID_3923&PID_7B42\37000009"]        # another maker
    monkeypatch.setattr(flipper_mod, "list_ports", lambda: [Port("USB", "", i) for i in ids])
    assert find_flippers() == [A, B]


def test_pylablib_loads_without_numba_and_pyqt5():
    """As in the installed app, which has neither. In a program of its own, as
    a module is only imported once."""
    program = """
import sys
class Missing:
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in ("numba", "llvmlite", "PyQt5"):
            raise ModuleNotFoundError(name)
sys.meta_path.insert(0, Missing())
from app.hardware.flipper import open_mff
try:
    open_mff("37999999")  # not plugged in
except Exception as err:
    print(type(err).__name__)
print("pylablib.devices.Thorlabs.kinesis" in sys.modules, "numba" in sys.modules)
"""
    result = subprocess.run([sys.executable, "-c", program], cwd=Path(__file__).parents[1],
                            capture_output=True, text=True, timeout=60)
    assert result.stdout.split("\n")[:2] == ["ThorlabsBackendError", "True False"], result.stderr


def test_scan_connects_all_without_moving_them(rig, monkeypatch):
    monkeypatch.setattr(SimulatedMFF, "move_to_state", lambda *_: pytest.fail("moved"))
    states = FlipperMirrors().scan()
    assert [(s.serial, s.connected, s.position, s.moving) for s in states] == [
        (A, True, 0, False), (B, True, 0, False)]


def test_move_one_mirror(rig):
    mirrors = FlipperMirrors()
    mirrors.scan()
    a, b = mirrors.move(B, 1)
    assert (b.position, b.moving) == (None, True) and (a.position, a.moving) == (0, False)
    rig.now += 1
    a, b = mirrors.read()
    assert (b.position, b.moving, b.problem) == (1, False, "") and a.position == 0


def test_the_old_position_just_after_a_move_is_not_shown(rig):
    mirrors = FlipperMirrors()
    mirrors.scan()
    rig.plugged[A].move_to_state = lambda _position: None  # it never leaves 0
    state = mirrors.move(A, 1)[0]
    assert state.position is None and state.moving
    rig.now += flipper_mod.MOVE_TIMEOUT_S + 1
    state = mirrors.read()[0]
    assert state.position == 0 and not state.moving
    assert "Did not reach position 1" in state.problem


def test_scan_again_keeps_adds_and_removes(rig):
    b = rig.plugged.pop(B)
    mirrors = FlipperMirrors()
    assert [s.serial for s in mirrors.scan()] == [A]
    rig.plugged = {B: b}
    assert [s.serial for s in mirrors.scan()] == [B]
    assert rig.closed == [A]
    mirrors.scan()
    assert rig.opened == [A, B], "B was not opened twice"
    mirrors.close()
    assert rig.closed == [A, B]


def test_one_that_cannot_be_opened_does_not_stop_the_others(rig):
    works, rig.plugged[A] = rig.plugged[A], RuntimeError("in use")
    mirrors = FlipperMirrors()
    a, b = mirrors.scan()
    assert not a.connected and "in use" in a.problem and b.connected
    assert not mirrors.move(A, 1)[0].connected, "ignored"
    rig.plugged[A] = works
    assert mirrors.scan()[0].connected, "tried again"


@pytest.mark.parametrize("action", [lambda m: m.read(), lambda m: m.move(A, 1)])
def test_one_that_is_unplugged(rig, action):
    mirrors = FlipperMirrors()
    mirrors.scan()

    def gone(*_):
        raise OSError("no device")
    rig.plugged[A].get_status_n = rig.plugged[A].move_to_state = gone
    a, b = action(mirrors)
    assert not a.connected and "no device" in a.problem and b.connected
    assert rig.closed == [A]