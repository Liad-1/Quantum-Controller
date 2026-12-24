"""
DevicePanel: pick a device of the chosen kind, myDAQ or mioDAQ (in debug mode
also a simulated one), and connect / disconnect.

Looking for devices runs on a background Worker: the NI driver can take
minutes to answer (e.g. while its NI Device Loader service is stopped), and
the window must not wait for it. Until the first search ends only the
simulated device (debug mode) is listed.
Layout: app/gui/ui/device_panel.ui.
"""

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QApplication, QGroupBox

from app.config import MYDAQ_DEVICE
from app.gui.qtbase import Relay, Worker, set_status
from app.gui.ui.ui_device_panel import Ui_DevicePanel
from app.hardware.mydaq import KINDS, MYDAQ, SIMULATED, find_devices


class DevicePanel(QGroupBox):
    found = Signal()        # refresh() ended: see available_kinds()
    kind_chosen = Signal(str)  # auto_connect() switched to another kind

    def __init__(self, session, simulated=False, kind=MYDAQ, parent=None):
        """
        simulated: offer simulated devices too (debug mode).
        kind: the kind of device listed (MYDAQ or MIODAQ); see set_kind().
        """
        super().__init__(parent)
        self.simulated = simulated
        self.kind = kind
        # (name, kind) from the last search; kind None = any
        self._found = [(SIMULATED, None)] if simulated else []
        self._waiting = None  # callbacks for the running search, None when idle
        self._relay = Relay(self)
        self.ui = Ui_DevicePanel()
        self.ui.setupUi(self)
        self.session = session

        self.ui.refreshButton.clicked.connect(lambda: self.refresh())
        self.ui.connectButton.clicked.connect(self._toggle)

        session.subscribe(self._update)
        session.lost.connect(self._on_lost)
        self._show_devices(searched=False)

    @property
    def searching(self):
        return self._waiting is not None

    def device_names(self):
        combo = self.ui.device
        return [combo.itemText(i) for i in range(combo.count())]

    def available_kinds(self):
        """The kinds with a device found (all of them with a simulated one)."""
        kinds = {kind for _, kind in self._found}
        return set(KINDS) if None in kinds else kinds

    def set_kind(self, kind):
        """List the devices of `kind` only."""
        self.kind = kind
        self._show_devices()

    def refresh(self, on_finished=lambda: None):
        """Look for devices in the background; then emit `found` and call
        on_finished(). While a search runs, wait for that one instead."""
        if self._waiting is not None:
            self._waiting.append(on_finished)
            return
        self._waiting = [on_finished]
        self._set_status("Looking for myDAQs and mioDAQs…")
        self._update()
        simulated = self.simulated
        Worker(lambda: find_devices(simulated=simulated),
               on_done=self._searched, on_error=lambda _err: self._searched([]),
               relay=self._relay).start()

    def _searched(self, found):
        """On the GUI thread, when the search has ended."""
        waiting, self._waiting = self._waiting, None
        self._found = found
        self._show_devices()
        self.found.emit()
        for callback in waiting or []:
            callback()

    def _show_devices(self, searched=True):
        """searched: False until the first search has ended (then there is no
        "none found" to report yet)."""
        names = [name for name, kind in self._found if kind in (self.kind, None)]
        combo = self.ui.device
        current = combo.currentText()
        combo.clear()
        combo.addItems(names)
        if current in names:
            combo.setCurrentText(current)
        elif MYDAQ_DEVICE in names:
            combo.setCurrentText(MYDAQ_DEVICE)
        if self.searching:
            pass  # "Looking for…" stays until the search ends
        elif not searched:
            self._set_status("Not connected")
        elif not self.session.connected:
            if not names:
                self._set_status(f"No {self.kind} found. Check the USB cable and "
                                 "then press Refresh.", warn=True)
            elif names == [SIMULATED]:
                self._set_status(f"No {self.kind} found. "
                                 "Simulated device available.")
            else:
                self._set_status("Not connected")
        self._update()

    def auto_connect(self, on_finished=lambda: None):
        """Look for devices, then connect to the first one of the chosen kind
        that opens; if there is none, of the first kind found. Otherwise, in
        debug mode, to the simulated one. Then on_finished()."""
        def connect():
            self._connect_found()
            on_finished()

        self.refresh(connect)

    def _connect_found(self):
        real ={kind for _, kind in self._found if kind is not None}
        if self.kind not in real and real:
            self.set_kind(next(kind for kind in KINDS if kind in real))
            self.kind_chosen.emit(self.kind)
        failed = []
        for name in self.device_names():
            if name == SIMULATED:
                continue
            self.ui.device.setCurrentText(name)
            if self.connect_device():
                self._set_status(f"Connected: {name} (found automatically)")
                return
            failed.append(name)
        problem = (f"Could not open {', '.join(failed)} (in use by NI MAX / "
                   "LabVIEW, or unplugged?)")
        if not self.simulated:
            if failed:  # else refresh() has said that there is none
                self._set_status(f"{problem}. Press Connect to retry.", warn=True)
            return
        self.ui.device.setCurrentText(SIMULATED)
        self.connect_device()
        if failed:
            self._set_status(f"{problem} - using the simulated device. "
                             "Press Disconnect, then Connect to retry.", warn=True)
        else:
            self._set_status(f"No {self.kind} found - connected to the simulated device.")

    def _toggle(self):
        if self.session.connected:
            self.disconnect_device()
        else:
            self.connect_device()

    def connect_device(self):
        """Connect to the selected device; returns True on success."""
        name = self.ui.device.currentText()
        QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
        QApplication.processEvents()  # show the cursor before the ~1 s reset
        try:
            self.session.open(name, self.kind)
        except Exception as err:
            self._set_status(f"Could not connect to {name}: {err}\n"
                             "Check the USB cable, and close NI MAX test panels, "
                             f"LabVIEW or other scripts using the {self.kind}.", warn=True)
            return False
        else:
            kind = f" (simulated {self.kind}, no hardware)" if name == SIMULATED else ""
            self._set_status(f"Connected: {name}{kind}")
            return True
        finally:
            QApplication.restoreOverrideCursor()

    def disconnect_device(self):
        name = self.session.device.name if self.session.connected else ""
        try:
            self.session.close()
        except Exception as err:
            self._set_status(f"Error while closing {name}: {err}", warn=True)
        else:
            self._set_status("Not connected")

    def _on_lost(self, problem):
        self._set_status(f"The {self.kind} stopped working and was disconnected: {problem}\n"
                         "Check the USB cable, then press Connect.", warn=True)

    def _set_status(self, text, warn=False):
        set_status(self.ui.status, text, warn)

    def _update(self):
        s, ui = self.session, self.ui
        ui.connectButton.setText("Disconnect" if s.connected else "Connect")
        idle = not self.searching
        ui.connectButton.setEnabled(not s.busy and idle and ui.device.count() > 0)
        ui.device.setEnabled(not s.connected and idle)
        ui.refreshButton.setEnabled(not s.connected and idle)
