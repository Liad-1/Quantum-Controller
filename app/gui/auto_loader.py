"""
AutoLoader: at start-up, goes through the PC's ports one by one, finds out what is
connected to each, compares it with the devices the app supports (SUPPORTED), and
connects the ones it knows. The loading screen (loading_screen.py) shows it.

How a device is recognized, whatever the name of its port:
  * USB devices by the vendor and product number they report. The vendor's own
    driver then says whether it really is one the app can use.
  * On an RS-232 port, which can't tell what is connected, by asking (Supported.ask):
    in the background, one port at a time, until everything that can answer is found.
Nothing is sent to a USB device the app doesn't know, nor to the shutter's port
(SHUTTER_PORT): its driver can't answer, and would act on the question.

A supported device that no port showed is looked for once more through its own
driver, all of them at the same time, in case Windows lists it differently.
After SEARCH_MS those still searching are shown as not loaded (the NI driver can take minutes
to answer while its NI Device Loader service is stopped); it goes on afterwards.

Connecting itself is done by the instrument's page (startup()), and the result
is kept in DeviceCheck.
"""

import traceback
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass

from PySide6.QtCore import QObject, QTimer, Signal

from app.config import SHUTTER_PORT
from app.gui.loading_screen import FAILED, LOADED, LOADING, SCANNING, SKIPPED
from app.gui.qtbase import Relay, Worker
from app.hardware import coolled, flipper
from app.hardware.microscope import NO_MICROSCOPE, ask_microscope, can_ask
from app.hardware.miodaq import MIODAQ
from app.hardware.ports import list_ports

STEP_MS = 200  # each port stays on "Scanning" this long, so it can be read
SEARCH_MS = 3000  # longest wait for devices that no port showed


@dataclass(frozen=True)
class Supported:
    checks: tuple          # its names in DeviceCheck
    usb_ids: tuple = ()    # (vendor, product); product None = any of the vendor's
    # On RS-232: ask(COM port) -> whether it answers there. Its starter is then given
    # the port ("" = not found, None = the ports could not be listed).
    ask: Callable | None = None
    # For a USB ID that other devices share: is_it(port) -> whether it is this one
    is_it: Callable | None = None

    def on(self, port):
        if port.usb_id in self.usb_ids:
            return self.is_it is None or bool(self.is_it(port))
        # Not a COM port: that is a USB-to-serial adapter of the same vendor
        return (port.usb_id is not None and not port.name.startswith("COM")
                and (port.usb_id[0], None) in self.usb_ids)


# The supported instruments: {name: how to recognize it}
SUPPORTED = {
    # 3923 = National Instruments (the mioDAQs have several products)
    "Waveform Generator": Supported((MIODAQ,), usb_ids=(("3923", None),)),
    # 151F = Opal Kelly, who make the USB board inside the Time Tagger
    "Time Tagger": Supported(("Time Tagger",), usb_ids=(("151F", None),)),
    "CoolLED pE-4000": Supported(("CoolLED pE-4000",), usb_ids=(coolled.USB_VID_PID,)),
    # All the mirrors are one instrument: its page finds the others itself
    "Flipper Mirrors": Supported(("Flipper Mirrors",), usb_ids=(flipper.USB_VID_PID,),
                                 is_it=flipper.serial_on),
    "NikonTE2000": Supported(("NikonTE2000",), ask=ask_microscope),
}


def identify(port):
    """The name in SUPPORTED of what reports itself on `port`, or None."""
    return next((name for name, device in SUPPORTED.items() if device.on(port)), None)


class AutoLoader(QObject):
    row_added = Signal(str, str)         # port, what is plugged in: the scan is now here
    row_changed = Signal(int, str, str)  # row, state (loading_screen.py), text
    ports_listed = Signal(int)           # how many ports will be scanned
    # The devices that are connected, and the instruments in SUPPORTED that are
    # not. Again after each search that only ends later.
    finished = Signal(list, list)

    def __init__(self, check, starters, parent=None):
        """
        check: the DeviceCheck the instruments report to.
        starters: {name in SUPPORTED: function that starts connecting it}
            (given the port if it has an `ask`, see Supported).
        """
        super().__init__(parent)
        self.check = check
        self.starters = starters
        self._relay = Relay(self)
        self._ports = deque()
        self._listed = False  # the ports could be listed
        self._rs232 = False   # there is a port to ask, or the shutter's
        self._rows = 0
        self._handled = {}    # instrument -> the port it was found on
        self._waiting = {}    # instrument -> row, while it is connecting
        self._last = False    # past the ports: finished once nothing is waiting
        self._stopped = False
        self._finished = False
        check.changed.connect(self._collect)

    def start(self):
        Worker(list_ports, on_done=self._scan, on_error=self._no_list,
               relay=self._relay).start()

    def stop(self):
        """The app is closing: connect nothing more."""
        self._stopped = True

    # --- the ports, one at a time

    def _no_list(self, err):
        row = self._add_row("Ports", "")
        self.row_changed.emit(row, FAILED, f"Could not list the ports: {err}")
        self._search_the_rest()

    def _scan(self, ports):
        self._ports, self._listed = deque(ports), bool(ports)
        self.ports_listed.emit(len(ports))
        self._next_port()

    def _next_port(self):
        if self._stopped:
            return
        if not self._ports:
            self._search_the_rest()
            return
        port = self._ports.popleft()
        row = self._add_row(port.name, port.description)
        QTimer.singleShot(STEP_MS, self, lambda: self._check_port(port, row))

    def _check_port(self, port, row):
        if self._stopped:
            return
        name = identify(port)
        self._rs232 = self._rs232 or port.anonymous
        if name is None and can_ask(port):
            self._ask(port, row)
        elif name is None and port.anonymous:
            self._skip(row, f"Not asked: set as the shutter's port, which can't answer "
                            f"(SHUTTER_PORT = {SHUTTER_PORT})")
        else:
            self._found(port, row, name)

    def _ask(self, port, row):
        """Ask the instruments not found yet whether they are on `port`."""
        asks = [(name, device.ask) for name, device in SUPPORTED.items()
                if device.ask and name not in self._handled]
        if not asks:
            self._skip(row, "Not asked: every RS-232 instrument is already found")
            return
        self.row_changed.emit(row, SCANNING, "Asking what is connected…")

        def failed(err):
            if not self._stopped:
                self._skip(row, f"Skipped: could not open it (used by another program?). {err}")

        def done(name):
            if not self._stopped:
                self._found(port, row, name, "Skipped: no supported device answered")

        Worker(lambda: next((name for name, ask in asks if ask(port.name)), None),
               on_done=done, on_error=failed, relay=self._relay).start()

    def _skip(self, row, text):
        self.row_changed.emit(row, SKIPPED, text)
        self._next_port()

    def _found(self, port, row, name, unknown="Skipped: not a supported device"):
        if name is None:
            self._skip(row, unknown)
        elif name in self._handled:
            self._skip(row, f"{name}: already handled at {self._handled[name]}")
        else:
            self._handled[name] = port.name
            self._expect(name, row, f"{name}: loading…")
            self._connect(name)

    # --- supported devices that no port showed

    def _search_the_rest(self):
        if self._stopped:
            return
        self._last = True
        rows = {name: self._add_row("Not on a port", name)
                for name in SUPPORTED if name not in self._handled}
        for name, row in rows.items():
            device = SUPPORTED[name]
            if self._listed and device.ask and not self._rs232:
                self.check.report(name, False, NO_MICROSCOPE)
                self.row_changed.emit(row, SKIPPED, "Not found: no RS-232 port on this PC")
            else:
                self._expect(name, row, "Searching with its driver…")
        # Only once all are expected: one that ends at once must not end the scan
        for name in list(self._waiting):
            self._connect(name)
        self._finish_if_done()
        QTimer.singleShot(SEARCH_MS, self, self._finish)

    # --- connecting

    def _add_row(self, port, found):
        self.row_added.emit(port, found)
        row, self._rows = self._rows, self._rows + 1
        self.row_changed.emit(row, SCANNING, "Scanning…")
        return row

    def _expect(self, name, row, text):
        self.row_changed.emit(row, LOADING, text)
        self._waiting[name] = row

    def _connect(self, name):
        try:
            if SUPPORTED[name].ask:
                self.starters[name](self._handled.get(name, "" if self._listed else None))
            else:
                self.starters[name]()
        except Exception as err:
            traceback.print_exc()
            for check in SUPPORTED[name].checks:
                self.check.report(check, False, str(err))

    def _collect(self):
        """A result came in: show the instruments that have ended, and go on."""
        for name, row in list(self._waiting.items()):
            results = [self.check.results[check] for check in SUPPORTED[name].checks]
            if None in results:
                continue
            del self._waiting[name]
            # The one that is available, else why none is
            available, details = max(results, key=lambda result: result[0])
            if available:
                state, text = LOADED, f"Loaded. {details}"
            elif name in self._handled:
                state, text = FAILED, f"{name}: not loaded. {details}"
            else:
                state, text = SKIPPED, f"Not found. {details}"
            self.row_changed.emit(row, state, text)
            if self._finished:
                self._report()
            elif not self._last:
                self._next_port()
        self._finish_if_done()

    def _finish_if_done(self):
        if self._last and not self._waiting:
            self._finish()

    def _finish(self):
        """The searches still running report to DeviceCheck when they end."""
        if not self._stopped:
            self._stopped = self._finished = True
            for row in self._waiting.values():
                self.row_changed.emit(row, SKIPPED, "No answer yet: still searching in the background")
            self._report()

    def _report(self):
        loaded = self.check.available()
        self.finished.emit(loaded, [name for name, device in SUPPORTED.items()
                                    if not set(device.checks) & set(loaded)])
