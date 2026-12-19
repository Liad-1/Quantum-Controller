"""
The widgets' icons: SVG files in icons/, with their color filled in (see
icons/LICENSE). pymmcore-widgets downloaded them from the Iconify API instead.
"""

from functools import cache
from pathlib import Path

from pymmcore_plus import DeviceType
from PySide6.QtGui import QIcon

ICON_DIR = Path(__file__).parent / "icons"


@cache
def icon(name: str) -> QIcon:
    """The icon in icons/<name>.svg."""
    return QIcon(str(ICON_DIR / f"{name}.svg"))


# pymmcore-widgets' StandardIcon.for_device_type, except SignalIO: that was a
# Font Awesome icon, here Material Design's square wave like the others.
_DEVICE_ICONS: dict[DeviceType, str] = {
    DeviceType.Any: "device-any",
    DeviceType.AutoFocus: "device-autofocus",
    DeviceType.Camera: "device-camera",
    DeviceType.Core: "device-core",
    DeviceType.Galvo: "device-galvo",
    DeviceType.Generic: "device-generic",
    DeviceType.Hub: "device-hub",
    DeviceType.ImageProcessor: "device-imageprocessor",
    DeviceType.Magnifier: "device-magnifier",
    DeviceType.Shutter: "device-shutter",
    DeviceType.SignalIO: "device-signalio",
    DeviceType.SLM: "device-slm",
    DeviceType.Stage: "device-stage",
    DeviceType.State: "device-state",
    DeviceType.Unknown: "device-unknown",
    DeviceType.XYStage: "device-xystage",
    DeviceType.Serial: "device-serial",
}


def device_icon(device_type: DeviceType) -> QIcon:
    """The icon for a type of device, in gray."""
    return icon(_DEVICE_ICONS.get(device_type, "device-unknown"))
