"""
AutoLoader: at start-up, goes through the PC's ports one by one, compares what
is plugged into each with the devices the app supports (SUPPORTED), and
connects the ones it knows. The loading screen (loading_screen.py) shows it.

How a port is recognized (nothing is sent to an unknown device):
  * USB devices by their USB vendor, and product where it is known. The vendor's
    own driver then says whether it really is one the app can use.
  * The microscope and its shutter by their COM port, which is fixed in
    LabMicroScope.cfg: a plain serial port can't tell what is plugged into it.

A supported device that no port showed is looked for once more through its own
driver, all of them at the same time, in case Windows lists it differently.
After SEARCH_MS those still searching are shown as not loaded (the NI driver can take minutes
to answer while its NI Device Loader service is stopped); it goes on afterwards.

Connecting itself is done by the instrument's page (startup()), and the result
is kept in DeviceCheck.
"""

import traceback
from collections import deque
from dataclasses import dataclass

from PySide6.QtCore import QObject, QTimer, Signal

from app.gui.loading_screen import FAILED, LOADED, LOADING, SCANNING, SKIPPED
from app.gui.qtbase import Relay, Worker
from app.hardware import coolled
from app.hardware.microscope import SerialPort, UniblitzShutter
from app.hardware.mydaq import KINDS
from app.hardware.ports import list_ports

STEP_MS = 200  # each port stays on "Scanning" this long, so it can be read
SEARCH_MS = 3000  # longest wait for devices that no port showed


@dataclass(frozen=True)
class Supported:
    checks: tuple          # its names in DeviceCheck
    usb_ids: tuple = ()    # (vendor, product); product None = any of the vendor's
    com_ports: tuple = ()  # the fixed COM ports it is on

    def on(self, port):
        if port.usb_id in self.usb_ids or port.name in self.com_ports:
            return True
        # Not a COM port: that is a USB-to-serial adapter of the same vendor
        return (port.usb_id is not None and not port.name.startswith("COM")
                and (port.usb_id[0], None) in self.usb_ids)


# {instrument: how to recognize it}. A port is given to the first one that fits,
# so the ones known by COM port only come last.
SUPPORTED = {
    # 3923 = National Instruments (the myDAQ is 755B; the mioDAQs have several)
    "Waveform Generator": Supported(tuple(KINDS), usb_ids=(("3923", None),)),
    # 151F = Opal Kelly, who make the USB board inside the Time Tagger
    "Time Tagger": Supported(("Time Tagger",), usb_ids=(("151F", None),)),
    "CoolLED pE-4000": Supported(("CoolLED pE-4000",), usb_ids=(coolled.USB_VID_PID,)),
    "NikonTE2000": Supported(("NikonTE2000",),
                             com_ports=(SerialPort.label, UniblitzShutter.label)),
}


def identify(port):
    """The name in SUPPORTED of what is on `port`, or None."""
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
        starters: {name in SUPPORTED: function that starts connecting it}.
        """
        super().__init__(parent)
        self.check = check
        self.starters = starters
        self._relay = Relay(self)
        self._ports = deque()
        self._listed = False  # the ports could be listed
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
        if name is None:
            self.row_changed.emit(row, SKIPPED, "Skipped: not a supported device")
            self._next_port()
        elif name in self._handled:
            self.row_changed.emit(row, SKIPPED,
                                  f"{name}: already handled at {self._handled[name]}")
            self._next_port()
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
            if self._listed and device.com_ports:  # its driver can't search either
                self.check.report(name, False, f"{device.com_ports[0]} is not on this PC")
                self.row_changed.emit(row, SKIPPED,
                                      f"Not found: no {' or '.join(device.com_ports)} on this PC")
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
            # The kind connected (myDAQ or mioDAQ), else why none is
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
