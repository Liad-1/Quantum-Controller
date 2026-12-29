"""Which device is on a port (auto_loader.identify), and the list of ports."""

import sys

import pytest

import app.hardware.ports as ports_mod
from app.gui.auto_loader import identify
from app.hardware.ports import Port, list_ports


@pytest.mark.parametrize("name, hardware_id, device", [
    ("USB port 1 (hub 1)", r"USB\VID_3923&PID_7B42\0123", "Waveform Generator"),
    ("USB port 1 (hub 1)", r"USB\VID_151F&PID_0120\1839", "Time Tagger"),
    ("COM7", r"USB\VID_0483&PID_A080&MI_00\6&1", "CoolLED pE-4000"),
    ("COM4", r"USB\VID_0483&PID_A080&MI_00\6&1", "CoolLED pE-4000"),  # not the microscope
    ("COM4", r"ACPI\PNP0501\1", "NikonTE2000"),
    ("COM5", r"FTDIBUS\VID_0403+PID_6001+A1\0000", "NikonTE2000"),
    ("COM4", r"FTDIBUS\VID_3923+PID_0001+A1\0000", "NikonTE2000"),  # an NI serial adapter
    ("COM1", r"ACPI\PNP0501\0", None),
    ("USB port 2 (hub 1)", r"USB\VID_0483&PID_5740\1", None),  # same vendor as the pE-4000
    ("USB port 2 (hub 1)", r"USB\VID_05AC&PID_024F\5", None),
])
def test_identify(name, hardware_id, device):
    assert identify(Port(name, "", hardware_id)) == device


def test_list_leaves_out_hubs_parts_and_the_usb_side_of_com_ports(monkeypatch):
    usb = [r"USB\ROOT_HUB30\1", r"USB\VID_1111&PID_2222\HUB", r"USB\VID_3923&PID_7B42\A",
           r"USB\VID_3923&PID_7B42&MI_00\B", r"USB\VID_0403&PID_6001\C"]
    com = [r"FTDIBUS\VID_0403+PID_6001+C\0000", r"ACPI\PNP0501\0", r"ACPI\PNP0400\1"]
    values = {(com[0] + r"\Device Parameters", "PortName"): "COM10",
              (com[1] + r"\Device Parameters", "PortName"): "COM4",
              (com[2] + r"\Device Parameters", "PortName"): "LPT1",
              (usb[1], "Service"): "USBHUB3",
              (usb[2], "LocationInformation"): "Port_#0002.Hub_#0001",
              (usb[2], "DeviceDesc"): "@oem87.inf,%device.ddesc1%;NI mioDAQ"}
    monkeypatch.setattr(ports_mod.sys, "platform", "win32")
    monkeypatch.setattr(ports_mod, "_device_ids",
                        lambda _which, kind: com if kind == ports_mod.BY_CLASS else usb)
    monkeypatch.setattr(ports_mod, "_value", lambda key, name: values.get((key, name), ""))
    monkeypatch.setattr(ports_mod, "_reported_name", lambda _id: "")
    monkeypatch.setattr(ports_mod, "_serialcomm", lambda: ["COM4", "COM3"])
    found = list_ports()
    assert [port.name for port in found] == ["COM3", "COM4", "COM10", "USB port 2 (hub 1)"]
    assert found[-1].description == "NI mioDAQ"


@pytest.mark.skipif(sys.platform != "win32", reason="Windows only")
def test_this_pc_can_be_listed():
    """The real Windows calls (read-only: no port is opened)."""
    for port in list_ports():
        assert port.name and port.description
