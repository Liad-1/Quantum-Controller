"""
The controls copied from pymmcore-widgets (app/gui/microscope/mm_widgets), on a
Micro-Manager core with Python devices in place of the microscope: a turret
and a shutter, named like the real ones.
"""

import pytest
from pymmcore_plus.experimental.unicore import ShutterDevice, StateDevice, UniMMCore, pymm_property

from app.config import MM_PATH
from app.gui.microscope.mm_widgets import DevicePropertyTable, PropertyWidget, ShuttersWidget
from app.gui.microscope.mm_widgets._icons import _DEVICE_ICONS, ICON_DIR, icon
from app.gui.startup import make_application


class Turret(StateDevice):
    def __init__(self):
        super().__init__({0: "Empty", 1: "10x", 2: "40x"})
        self._state = 0

    def get_state(self):
        return self._state

    def set_state(self, position):
        self._state = position


class Shutter(ShutterDevice):
    def __init__(self):
        super().__init__()
        self._open = False
        self._number = "1"

    def get_open(self):
        return self._open

    def set_open(self, open):
        self._open = open

    @pymm_property(allowed_values=["1", "2", "3"], name="Shutter Number")
    def number(self):
        return self._number

    @number.setter
    def number(self, value):
        self._number = value


@pytest.fixture
def core(qtbot):
    make_application()  # before the core, so its events are Qt signals
    mmc = UniMMCore(mm_path=MM_PATH)  # given the folder, it doesn't look for an install
    mmc.loadPyDevice("Nosepiece", Turret())
    mmc.loadPyDevice("Uniblitz-Shutter", Shutter())
    mmc.initializeAllDevices()
    yield mmc
    mmc.unloadAllDevices()


def test_property_widget_sets_and_follows_the_core(core, qtbot):
    widget = PropertyWidget("Nosepiece", "Label", mmcore=core)
    qtbot.addWidget(widget)
    combo = widget.inner_widget
    assert [combo.itemText(i) for i in range(combo.count())] == ["Empty", "10x", "40x"]
    assert widget.value() == "Empty"

    combo.setCurrentText("40x")  # the user picks a position
    assert core.getState("Nosepiece") == 2

    core.setProperty("Nosepiece", "Label", "10x")  # another panel moves the turret
    qtbot.waitUntil(lambda: widget.value() == "10x", timeout=2_000)


def test_property_widget_refuses_a_missing_property(core, qtbot):
    with pytest.raises(ValueError, match="no property"):
        PropertyWidget("Uniblitz-Shutter", "Speed", mmcore=core)


def test_shutter_widget_opens_and_closes(core, qtbot):
    widget = ShuttersWidget("Uniblitz-Shutter", autoshutter=False, button_text_open="Open",
                            button_text_closed="Closed", mmcore=core)
    qtbot.addWidget(widget)
    button = widget.shutter_button
    assert button.text() == "Closed" and not button.icon().isNull()

    # The button follows the core's shutterOpenChanged event, which a real
    # adapter sends through Micro-Manager's callback; a Python device does
    # not (with the original pymmcore-widgets too), so the test sends it.
    button.click()
    assert core.getShutterOpen("Uniblitz-Shutter")
    core.events.shutterOpenChanged.emit("Uniblitz-Shutter", True)
    assert button.text() == "Open"

    button.click()
    assert not core.getShutterOpen("Uniblitz-Shutter")
    core.events.shutterOpenChanged.emit("Uniblitz-Shutter", False)
    assert button.text() == "Closed"


def test_property_table_lists_every_property_with_icons(core, qtbot):
    table = DevicePropertyTable(enable_property_widgets=False, mmcore=core)
    qtbot.addWidget(table)
    names = [table.item(row, 0).text() for row in range(table.rowCount())]
    assert "Nosepiece-Label" in names and "Uniblitz-Shutter-Shutter Number" in names
    for row in range(table.rowCount()):
        assert not table.item(row, 0).icon().isNull(), names[row]
        assert not table.cellWidget(row, 1).isEnabled()

    table.filterDevices("shutter")
    shown = [names[row] for row in range(table.rowCount()) if not table.isRowHidden(row)]
    assert shown and all("Shutter" in name for name in shown)


def test_every_icon_file_draws(qtbot):
    make_application()
    names = ["shutter-open", "shutter-closed", *_DEVICE_ICONS.values()]
    assert {f"{name}.svg" for name in names} == {f.name for f in ICON_DIR.glob("*.svg")}
    for name in names:
        assert not icon(name).pixmap(16, 16).isNull(), name
