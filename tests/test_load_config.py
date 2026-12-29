"""
Loading a Micro-Manager config device by device (app.hardware.microscope.load_config),
on a fake core: no drivers, no hardware. The lock around it: test_driver_lock.py.
"""

import pytest
from pymmcore_plus import DeviceType

from app.config import MM_CONFIG
from app.hardware.microscope import load_config


class FakeCore:
    """Records every call. `errors` maps a call, as (method, first argument), to
    the error it raises."""

    TYPES = {"COM4": DeviceType.Serial, "COM5": DeviceType.Serial,
             "MicroscopePort": DeviceType.Serial, "ShutterPort": DeviceType.Serial, "Hub": DeviceType.Hub,
             "TE2000": DeviceType.Hub}

    def __init__(self, errors=None):
        self.errors, self.calls, self.loaded = errors or {}, [], []

    def getDeviceType(self, label):
        return self.TYPES.get(label, DeviceType.State)

    def getLoadedDevices(self):
        return list(self.loaded)

    def __getattr__(self, method):
        def call(*args):
            self.calls.append((method, *args))
            if (method, args[0]) in self.errors:
                raise self.errors[method, args[0]]
            if method == "loadDevice":
                self.loaded.append(args[0])
            elif method == "unloadDevice":
                self.loaded.remove(args[0])
        return call

    def args(self, method):
        return [args for name, *args in self.calls if name == method]

    def initialized(self):
        return [label for label, in self.args("initializeDevice")]


@pytest.fixture
def config(tmp_path):
    def write(text):
        path = tmp_path / "test.cfg"
        path.write_text(text, encoding="utf-8")
        return str(path)
    return write


DEVICES = """
Device,Turret,Lib,TurretAdapter
Device,Hub,Lib,HubAdapter
Device,COM4,SerialManager,COM4
Device,Other,Lib2,OtherAdapter
Parent,Turret,Hub
"""


def test_every_command_reaches_the_core(config):
    core = FakeCore()
    failed = load_config(core, config(DEVICES + """
Property,Hub,Port,COM4
Property,Other,Text,a,b
Property,Other,Empty,
Property,Core,Initialize,1
Property,Core,AutoShutter,1
Label,Turret,2,Dapi, long
FocusDirection,Other,-1
Delay,Other,12.5
ConfigGroup,Channel,Create
ConfigGroup,Channel,Dapi,Turret,Label,Dapi, long
"""))
    assert failed == {}
    assert core.args("loadDevice")[0] == ["Turret", "Lib", "TurretAdapter"]
    assert core.args("setParentLabel") == [["Turret", "Hub"]]
    assert core.args("setProperty") == [["Hub", "Port", "COM4"], ["Other", "Text", "a,b"],
                                        ["Other", "Empty", ""], ["Core", "AutoShutter", "1"]]
    assert core.args("defineStateLabel") == [["Turret", 2, "Dapi, long"]]
    assert core.args("setFocusDirection") == [["Other", -1]]
    assert core.args("setDeviceDelayMs") == [["Other", 12.5]]
    assert core.args("defineConfigGroup") == [["Channel"]]
    assert core.args("defineConfig") == [["Channel", "Dapi", "Turret", "Label", "Dapi, long"]]


def test_comments_and_other_lines_are_ignored(config):
    core = FakeCore()
    assert load_config(core, config("# Device,A,Lib,A\n\n  \nDevice,A\nLabel,A,1\n"
                                    "PixelSize_um,Res10x,1.0\nEquipment,x,y,z\n")) == {}
    assert core.calls == []


@pytest.mark.parametrize("line", ["", "Property,Core,Initialize,1\n"])
def test_ports_then_hubs_then_the_rest_are_initialized_once(config, line):
    core = FakeCore()
    load_config(core, config("Property,Core,Initialize,0\n" + DEVICES + line))
    assert core.initialized() == ["COM4", "Hub", "Turret", "Other"]


def test_labels_are_defined_after_initializing(config):
    core = FakeCore()
    load_config(core, config(DEVICES + "Property,Core,Initialize,1\nLabel,Turret,0,A\n"))
    names = [call[0] for call in core.calls]
    assert names.index("defineStateLabel") > names.index("initializeDevice")


@pytest.mark.parametrize("step", ["loadDevice", "initializeDevice"])
def test_devices_of_a_failed_hub_are_left_out(config, step):
    core = FakeCore({(step, "Hub"): RuntimeError("no answer")})
    failed = load_config(core, config(DEVICES + "Property,Core,Initialize,1\n"
                                                "Label,Turret,0,A\nLabel,Other,0,B\n"))
    assert failed == {"Hub": "no answer", "Turret": "its hub Hub failed to load"}
    assert "Turret" not in core.initialized()
    assert core.loaded == ["COM4", "Other"], "the failed ones are unloaded"
    assert core.args("defineStateLabel") == [["Other", 0, "B"]]


def test_device_with_a_refused_setting_is_left_out(config):
    core = FakeCore({("setProperty", "Other"): RuntimeError("bad value")})
    failed = load_config(core, config(DEVICES + "Property,Other,A,1\nProperty,Other,B,2\n"))
    assert failed == {"Other": "bad value"}, "the first error"
    assert core.args("setProperty") == [["Other", "A", "1"]]
    assert core.initialized() == ["COM4", "Hub", "Turret"]


def test_error_without_a_text_is_named(config):
    core = FakeCore({("loadDevice", "Other"): RuntimeError()})
    assert load_config(core, config(DEVICES)) == {"Other": "RuntimeError"}


def test_device_that_cannot_be_unloaded_does_not_stop_the_rest(config):
    core = FakeCore({("initializeDevice", "Hub"): RuntimeError("no answer"),
                     ("unloadDevice", "Hub"): RuntimeError("stuck")})
    assert load_config(core, config(DEVICES))["Hub"] == "no answer"
    assert "Other" in core.initialized()


def test_failing_core_settings_and_groups_are_skipped(config):
    error = RuntimeError("refused")
    core = FakeCore({("setProperty", "Core"): error, ("defineConfigGroup", "Channel"): error,
                     ("loadDevice", "Turret"): error})
    failed = load_config(core, config(DEVICES + """
Property,Core,Shutter,Turret
ConfigGroup,Channel,Create
ConfigGroup,Channel,Dapi,Turret,State,1
ConfigGroup,Channel,Dapi,Other,State,2
"""))
    assert list(failed) == ["Turret"]
    assert core.args("defineConfig") == [["Channel", "Dapi", "Other", "State", "2"]]


def test_missing_config_is_refused(tmp_path):
    with pytest.raises(FileNotFoundError, match="config not found"):
        load_config(FakeCore(), str(tmp_path / "none.cfg"))


def test_the_bundled_config_loads_every_device():
    core = FakeCore()
    assert load_config(core, MM_CONFIG) == {}
    assert core.initialized()[:3] == ["MicroscopePort", "ShutterPort", "TE2000"]
    assert sorted(core.initialized()) == sorted(core.loaded)
    assert {"Lamp", "Nosepiece", "Focus"} <= set(core.loaded)
    assert ["TE2000", "Port", "MicroscopePort"] in core.args("setProperty")


def test_the_ports_found_replace_those_of_the_config():
    core = FakeCore()
    assert load_config(core, MM_CONFIG, {"MicroscopePort": "COM9", "ShutterPort": "COM3"}) == {}
    loaded = core.args("loadDevice")
    assert ["MicroscopePort", "SerialManager", "COM9"] in loaded
    assert ["ShutterPort", "SerialManager", "COM3"] in loaded


def test_without_the_microscope_only_the_shutter_is_loaded():
    core = FakeCore()
    failed = load_config(core, MM_CONFIG, {"MicroscopePort": "", "ShutterPort": "COM5"})
    assert core.initialized() == core.loaded == ["ShutterPort"]
    assert "Is it switched on?" in failed["MicroscopePort"]
    assert {"TE2000", "Lamp", "Focus"} <= set(failed)
