"""
The three pymmcore-widgets controls the Microscope page uses, copied from
pymmcore-widgets 0.12.1 so the app does not need the whole package: importing
any part of it loaded all of it (and vispy), about 1.4 s at every start.

    PropertyWidget      - one device property: a dropdown, checkbox, slider…
    ShuttersWidget      - a shutter's open / close button
    DevicePropertyTable - every property of every loaded device

pymmcore-widgets is under the BSD 3-Clause License, in LICENSE here; keep it
with these files. Changed from the originals:
  * PySide6 instead of qtpy, and Qt's QSignalBlocker instead of superqt's
    signals_blocked;
  * the icons are SVG files in icons/ (see icons/LICENSE) instead of being
    downloaded from the Iconify API on first use, so ShuttersWidget has no
    icon options any more;
  * property_widget.py has no create_property_editor(), which only the
    package's configuration editors used.
"""

from app.gui.microscope.mm_widgets.device_property_table import DevicePropertyTable
from app.gui.microscope.mm_widgets.property_widget import PropertyWidget
from app.gui.microscope.mm_widgets.shutter_widget import ShuttersWidget

__all__ = ["DevicePropertyTable", "PropertyWidget", "ShuttersWidget"]
