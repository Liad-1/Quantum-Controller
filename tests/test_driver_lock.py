"""The microscope's and the pE-4000's Micro-Manager cores never create, load or
unload at the same time (DRIVER_LOCK): that corrupts memory and closes the app.
On stand-in cores (no drivers, no hardware)."""

import threading
import time

import pymmcore
import pytest

import app.hardware.coolled as coolled
import app.hardware.microscope as microscope


class Overlaps:
    """Runs one driver step at a time, and notes any that ran during another."""

    def __init__(self):
        self.running = threading.Lock()
        self.steps, self.found = set(), []

    def step(self, name):
        self.steps.add(name)
        alone = self.running.acquire(blocking=False)
        if not alone:
            self.found.append(name)
        time.sleep(0.002)  # long enough for the other thread to get in
        if alone:
            self.running.release()


@pytest.fixture
def overlaps(monkeypatch):
    seen = Overlaps()

    class Core:
        def __init__(self, mm_path=None):
            seen.step("create")
            self.loaded = []

        def loadDevice(self, label, _library, _device):
            seen.step("load")
            self.loaded.append(label)

        def unloadDevice(self, label):
            seen.step("unload one")
            self.loaded.remove(label)

        def unloadAllDevices(self):
            seen.step("unload all")
            self.loaded.clear()

        def getLoadedDevices(self):
            return list(self.loaded)

        def initializeDevice(self, label):
            if label == "Lamp":  # so load_config unloads it
                raise RuntimeError("no answer")

        def __getattr__(self, _name):  # properties, labels, ...: nothing to check
            return lambda *args: None

    monkeypatch.setattr(microscope, "CMMCorePlus", Core)
    monkeypatch.setattr(pymmcore, "CMMCore", Core)
    return seen


def test_the_two_cores_take_turns(overlaps):
    start, errors = threading.Barrier(2), []

    def repeat(connect_and_close):
        try:
            start.wait(timeout=10)
            for _ in range(5):
                connect_and_close()
        except Exception as err:
            errors.append(err)

    def scope():
        opened = microscope.open_microscope(port="COM4")
        assert list(opened.failed) == ["Lamp"]
        opened.close()

    def light():
        for _ in range(4):  # about as many steps as the microscope
            coolled.PE4000(coolled._serial_core("COM13"), "COM13").close()

    threads = [threading.Thread(target=repeat, args=(job,)) for job in (scope, light)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=30)
    assert not errors and not any(thread.is_alive() for thread in threads)
    assert overlaps.steps == {"create", "load", "unload one", "unload all"}
    assert overlaps.found == []
