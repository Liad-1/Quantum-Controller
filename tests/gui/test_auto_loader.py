"""The start-up port scan (auto_loader.py) and its loading screen, on made-up
ports and devices."""

import pytest

import app.gui.auto_loader as loader_mod
import app.gui.loading_screen as screen_mod
from app.gui.auto_loader import SUPPORTED, AutoLoader
from app.gui.device_check import DeviceCheck
from app.gui.loading_screen import LoadingScreen
from app.gui.startup import make_application
from app.hardware.ports import Port

EVERYTHING = ("myDAQ", "Time Tagger", "CoolLED pE-4000", "NikonTE2000")  # one kind of DAQ is enough
MOUSE = Port("USB port 1 (hub 1)", "Mouse", r"USB\VID_30FA&PID_1040\1")
MYDAQ = Port("USB port 2 (hub 1)", "NI myDAQ", r"USB\VID_3923&PID_755B\1")
COM4 = Port("COM4", "Communications Port", r"ACPI\PNP0501\1")
COM5 = Port("COM5", "Communications Port", r"ACPI\PNP0501\2")


class Rig:
    """A loader with its screen; `works` are the DeviceCheck names that connect."""

    def __init__(self, qtbot, works=()):
        make_application()
        self.check = DeviceCheck([c for device in SUPPORTED.values() for c in device.checks])
        self.started, self.works, self.opened = [], works, []
        self.loader = AutoLoader(self.check, {name: lambda name=name: self.connect(name)
                                              for name in SUPPORTED})
        self.screen = LoadingScreen()
        qtbot.addWidget(self.screen)
        self.screen.follow(self.loader)
        self.screen.done.connect(lambda: self.opened.append(True))
        self.screen.show()

    def connect(self, name):
        self.started.append(name)
        for check in SUPPORTED[name].checks:
            self.check.report(check, check in self.works, f"{check} details")

    def rows(self):
        table = self.screen.table
        return [[table.item(r, c).text() for c in range(3)] for r in range(table.rowCount())]


@pytest.fixture
def ports(monkeypatch):
    found = []
    monkeypatch.setattr(loader_mod, "list_ports", lambda: list(found))
    monkeypatch.setattr(loader_mod, "STEP_MS", 0)
    monkeypatch.setattr(screen_mod, "SHOW_RESULT_MS", 0)
    return found


def test_known_devices_are_loaded_and_others_skipped(qtbot, ports):
    ports += [COM4, COM5, MOUSE, MYDAQ]
    rig = Rig(qtbot, works=("myDAQ", "NikonTE2000"))
    with qtbot.waitSignal(rig.loader.finished) as finished:
        rig.loader.start()
    assert set(finished.args[0]) == {"myDAQ", "NikonTE2000"}
    assert rig.started[:2] == ["NikonTE2000", "Waveform Generator"], "in the order of the ports"
    assert sorted(rig.started) == sorted(SUPPORTED), "each once"
    rows = rig.rows()
    assert rows[0] == ["COM4", "Communications Port", "Loaded. NikonTE2000 details"]
    assert rows[1][2] == "NikonTE2000: already handled at COM4"
    assert rows[2] == ["USB port 1 (hub 1)", "Mouse", "Skipped: not a supported device"]
    assert rows[3][2] == "Loaded. myDAQ details"
    assert rows[4:] == [["Not on a port", name, f"Not found. {name} details"]
                        for name in ("Time Tagger", "CoolLED pE-4000")]


def test_the_app_opens_by_itself_when_everything_is_loaded(qtbot, ports):
    ports += [COM4, MYDAQ]
    rig = Rig(qtbot, works=EVERYTHING)
    with qtbot.waitSignal(rig.loader.finished) as finished:
        rig.loader.start()
    assert finished.args[1] == []
    qtbot.waitUntil(lambda: rig.opened == [True])


@pytest.mark.parametrize("missing", ["Waveform Generator", "Time Tagger", "CoolLED pE-4000",
                                     "NikonTE2000"])
def test_the_app_does_not_open_by_itself_when_one_is_missing(qtbot, ports, missing):
    ports += [COM4, MYDAQ]
    rig = Rig(qtbot, works=set(EVERYTHING) - set(SUPPORTED[missing].checks))
    with qtbot.waitSignal(rig.loader.finished):
        rig.loader.start()
    qtbot.wait(100)
    assert rig.opened == []
    assert rig.screen.headline.text() == f"Not loaded: {missing}"
    rig.screen.open_button.click()
    assert rig.opened == [True]


def test_a_known_device_that_fails_is_shown_and_the_scan_goes_on(qtbot, ports):
    ports += [MYDAQ, MOUSE]
    rig = Rig(qtbot)

    def broken():
        raise RuntimeError("driver crashed")
    rig.loader.starters["Waveform Generator"] = broken
    with qtbot.waitSignal(rig.loader.finished):
        rig.loader.start()
    assert rig.rows()[0][2] == "Waveform Generator: not loaded. driver crashed"
    assert rig.rows()[1][2].startswith("Skipped")
    assert rig.screen.headline.text() == f"Not loaded: {', '.join(SUPPORTED)}"


def test_the_microscope_is_not_tried_without_its_com_ports(qtbot, ports):
    ports += [MOUSE]
    rig = Rig(qtbot)
    with qtbot.waitSignal(rig.loader.finished):
        rig.loader.start()
    assert "NikonTE2000" not in rig.started
    assert rig.check.results["NikonTE2000"] == (False, "COM4 is not on this PC")


def test_every_device_is_tried_when_the_ports_cannot_be_listed(qtbot, ports, monkeypatch):
    def fail():
        raise OSError("no access")
    monkeypatch.setattr(loader_mod, "list_ports", fail)
    rig = Rig(qtbot, works=("Time Tagger",))
    with qtbot.waitSignal(rig.loader.finished) as finished:
        rig.loader.start()
    assert "no access" in rig.rows()[0][2]
    assert sorted(rig.started) == sorted(SUPPORTED)
    assert finished.args[0] == ["Time Tagger"]


def test_the_app_can_be_opened_while_a_device_is_still_loading(qtbot, ports):
    ports += [MYDAQ, MOUSE]
    rig = Rig(qtbot)
    slow = []
    rig.loader.starters["Waveform Generator"] = lambda: slow.append(True)
    rig.loader.start()
    qtbot.waitUntil(lambda: slow == [True])
    assert rig.screen.headline.text() == "Waveform Generator: loading…"
    rig.screen.open_button.click()
    assert rig.opened == [True]
    with qtbot.waitSignal(rig.loader.finished):  # loading went on
        rig.connect("Waveform Generator")
    qtbot.wait(50)
    assert rig.opened == [True], "not opened a second time"


def test_the_app_waits_for_a_driver_that_answers_late(qtbot, ports, monkeypatch):
    monkeypatch.setattr(loader_mod, "SEARCH_MS", 50)
    ports += [COM4]
    rig = Rig(qtbot, works=EVERYTHING)
    rig.loader.starters["Waveform Generator"] = lambda: None
    with qtbot.waitSignal(rig.loader.finished):
        rig.loader.start()
    assert rig.rows()[1][1:] == ["Waveform Generator",
                                 "No answer yet: still searching in the background"]
    qtbot.wait(100)
    assert rig.opened == [], "not everything is loaded yet"
    assert rig.screen.headline.text() == "Not loaded: Waveform Generator"
    rig.connect("Waveform Generator")  # it answers after all
    assert rig.rows()[1][2] == "Loaded. myDAQ details"
    qtbot.waitUntil(lambda: rig.opened == [True])


def test_nothing_more_is_connected_once_the_app_closes(qtbot, ports):
    ports += [MYDAQ, COM4]
    rig = Rig(qtbot)
    rig.loader.starters["Waveform Generator"] = lambda: None
    rig.loader.start()
    qtbot.waitUntil(lambda: "loading" in rig.rows()[0][2] if rig.rows() else False)
    rig.loader.stop()
    rig.connect("Waveform Generator")
    qtbot.wait(50)
    assert rig.started == ["Waveform Generator"]
