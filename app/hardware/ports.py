"""
The ports of this PC and what is plugged into each: serial (COM) ports and USB
devices. Nothing is opened or sent to a device: it only reads what Windows knows.
For USB that includes the vendor and product number the device itself reports.

    for port in list_ports():
        print(port.name, port.description, port.hardware_id)
"""

import ctypes
import re
import sys
from dataclasses import dataclass

ENUM_KEY = r"SYSTEM\CurrentControlSet\Enum"
PORTS_CLASS = "{4d36e978-e325-11ce-bfc1-08002be10318}"  # Windows' "Ports (COM & LPT)"
# CM_Get_Device_ID_List filters (cfgmgr32.h)
# Chips in general USB-to-RS-232 adapters: they say nothing about what is behind them
ADAPTERS = {("0403", "6001"), ("0403", "6010"), ("0403", "6011"), ("0403", "6014"),
            ("0403", "6015"),                                        # FTDI
            ("067B", "2303"), ("067B", "23A3"), ("10C4", "EA60"),    # Prolific, Silicon Labs
            ("1A86", "7523"), ("1A86", "5523")}                      # CH340, CH341
BY_ENUMERATOR, PRESENT, BY_CLASS = 0x001, 0x100, 0x200


@dataclass(frozen=True)
class Port:
    name: str         # "COM4", "USB port 2 (hub 1)"
    description: str  # what is plugged in, as Windows calls it
    hardware_id: str  # "USB\\VID_3923&PID_755B\\0123ABC"; "" if not known

    @property
    def usb_id(self):
        """(vendor, product) as upper-case hex, e.g. ("3923", "755B"), or None."""
        # FTDI's serial driver writes VID_0403+PID_6001
        match = re.search(r"VID_([0-9A-F]{4})[&+]PID_([0-9A-F]{4})", self.hardware_id.upper())
        return match.groups() if match else None

    @property
    def anonymous(self):
        """A COM port that can't tell what is connected to it, so an instrument
        must be asked. Not a USB device with an ID of its own, and not Bluetooth,
        where opening the port calls the other side."""
        return (self.name.startswith("COM") and not self.hardware_id.upper().startswith("BTH")
                and (self.usb_id is None or self.usb_id in ADAPTERS))


def list_ports():
    """Every COM port, then every USB device plugged in (without hubs, and
    without the USB side of a COM port already listed). [] if not on Windows."""
    if sys.platform != "win32":
        return []
    serial = []
    for device_id in _device_ids(PORTS_CLASS, BY_CLASS):
        name = _value(rf"{device_id}\Device Parameters", "PortName")
        if name.startswith("COM"):  # not a printer port
            serial.append(Port(name, _description(device_id), device_id))
    known = {port.name for port in serial}
    serial += [Port(name, "Serial port", "") for name in _serialcomm() if name not in known]
    serial.sort(key=lambda port: (len(port.name), port.name))  # COM4 before COM10

    serial_ids = {port.usb_id for port in serial} - {None}
    usb = []
    for device_id in _device_ids("USB", BY_ENUMERATOR):
        port = Port(_usb_name(device_id), _description(device_id), device_id)
        if (port.usb_id is None or "&MI_" in device_id.upper()  # a root hub; part of a device
                or port.usb_id in serial_ids
                or _value(device_id, "Service").lower().startswith("usbhub")):
            continue
        usb.append(port)
    return serial + sorted(usb, key=lambda port: port.name)


def _device_ids(which, kind):
    """The device instance IDs of the present devices of a class or enumerator."""
    cfgmgr = ctypes.WinDLL("cfgmgr32")
    flags = kind | PRESENT
    size = ctypes.c_ulong()
    error = cfgmgr.CM_Get_Device_ID_List_SizeW(ctypes.byref(size), which, flags)
    if error:
        raise OSError(f"Windows could not list the ports (error {error})")
    buffer = ctypes.create_unicode_buffer(size.value + 1)
    error = cfgmgr.CM_Get_Device_ID_ListW(which, buffer, size, flags)
    if error:
        raise OSError(f"Windows could not list the ports (error {error})")
    return [device_id for device_id in buffer[:].split("\0") if device_id]


def _value(device_key, name):
    """A text value of a device's registry key, "" if it has none."""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, rf"{ENUM_KEY}\{device_key}") as key:
            return str(winreg.QueryValueEx(key, name)[0])
    except OSError:
        return ""


def _description(device_id):
    """The name the device gives itself, else the one its driver gives it."""
    return (_reported_name(device_id) or _value(device_id, "FriendlyName")
            # "@oem87.inf,%device.ddesc1%;NI mioDAQ"
            or _value(device_id, "DeviceDesc").rpartition(";")[2] or "Unknown device")


class _PropertyKey(ctypes.Structure):
    _fields_ = [("guid", ctypes.c_ubyte * 16), ("pid", ctypes.c_ulong)]


# DEVPKEY_Device_BusReportedDeviceDesc: {540b947e-8b40-45bc-a8a2-6a0b894cbda2}, 4
_REPORTED_NAME = _PropertyKey((ctypes.c_ubyte * 16)(
    *bytes.fromhex("7e940b54408bbc45a8a26a0b894cbda2")), 4)


def _reported_name(device_id):
    cfgmgr = ctypes.WinDLL("cfgmgr32")
    node, kind = ctypes.c_ulong(), ctypes.c_ulong()
    if cfgmgr.CM_Locate_DevNodeW(ctypes.byref(node), device_id, 0):
        return ""
    buffer = ctypes.create_unicode_buffer(256)
    size = ctypes.c_ulong(ctypes.sizeof(buffer))
    error = cfgmgr.CM_Get_DevNode_PropertyW(
        node, ctypes.byref(_REPORTED_NAME), ctypes.byref(kind), buffer, ctypes.byref(size), 0)
    return "" if error else buffer.value.strip()


def _usb_name(device_id):
    """"USB port 2 (hub 1)" from the location "Port_#0002.Hub_#0001"."""
    match = re.match(r"Port_#(\d+)\.Hub_#(\d+)", _value(device_id, "LocationInformation"))
    return f"USB port {int(match[1])} (hub {int(match[2])})" if match else "USB"


def _serialcomm():
    """Every COM port present, also those of drivers with a class of their own."""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DEVICEMAP\SERIALCOMM") as key:
            return [winreg.EnumValue(key, i)[1] for i in range(winreg.QueryInfoKey(key)[1])]
    except OSError:  # no COM ports at all
        return []
