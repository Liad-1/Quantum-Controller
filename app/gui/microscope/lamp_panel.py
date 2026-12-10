"""
LampPanel: Lamp.write(on=..., voltage=..., control=...).
"""

import tkinter as tk
from tkinter import ttk

from app.gui.microscope.base import NOT_LOADED, ScopePanel, now_label, range_text
from app.hardware.microscope import LAMP_VOLTAGE_RANGE

LABEL = "Lamp"


class LampPanel(ScopePanel):
    def __init__(self, master, session):
        super().__init__(master, session, "Lamp")

        ttk.Button(self, text="On", width=6,
                   command=lambda: self.write(LABEL, on=True)).grid(row=0, column=0, sticky="w")
        ttk.Button(self, text="Off", width=6,
                   command=lambda: self.write(LABEL, on=False)).grid(row=0, column=1, sticky="w")

        ttk.Label(self, text="Voltage").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.voltage = tk.StringVar()
        entry = ttk.Entry(self, textvariable=self.voltage, width=8)
        entry.grid(row=1, column=1, sticky="w", pady=(6, 0))
        entry.bind("<Return>", lambda e: self._set_voltage() or "break")
        self.range_label = ttk.Label(self, text="V", style="Status.TLabel")
        self.range_label.grid(row=1, column=2, sticky="w", padx=4, pady=(6, 0))
        ttk.Button(self, text="Set", width=5, command=self._set_voltage).grid(
            row=1, column=3, pady=(6, 0))

        ttk.Label(self, text="Control").grid(row=2, column=0, sticky="w", pady=(6, 0))
        self.control = tk.StringVar()
        self.control_combo = ttk.Combobox(self, textvariable=self.control,
                                          state="readonly", width=14)
        self.control_combo.grid(row=2, column=1, columnspan=2, sticky="w", pady=(6, 0))
        ttk.Button(self, text="Set", width=5,
                   command=lambda: self.write(LABEL, control=self.control.get())).grid(
            row=2, column=3, pady=(6, 0))

        self.now = now_label(self, row=3, column=0, columnspan=4, sticky="w", pady=(8, 0))
        self.start()

    def _limits(self):
        lo, hi = self.session.limits(LABEL, "Voltage")
        return (lo, hi) if (lo, hi) != (None, None) else LAMP_VOLTAGE_RANGE

    def _set_voltage(self):
        volts = self.number(self.voltage.get(), "Voltage")
        if volts is not None:
            self.write(LABEL, voltage=volts)

    def refresh(self):
        s = self.session
        if not s.connected:
            self.now.configure(text="Not connected.", style="Status.TLabel")
            return
        if LABEL in s.failed:
            self.now.configure(text=NOT_LOADED, style="Warn.TLabel")
            return
        self.now.configure(style="Status.TLabel")
        self.control_combo.configure(values=s.allowed(LABEL, "Control"))
        self.range_label.configure(text=f"V ({range_text(*self._limits())})")
        voltage, control = s.value(LABEL, "Voltage"), s.value(LABEL, "Control")
        if not self.voltage.get():
            self.voltage.set(voltage)
        if not self.control.get():
            self.control.set(control)
        on = {"1": "On", "0": "Off"}.get(s.value(LABEL, "OnOff"), s.value(LABEL, "OnOff"))
        self.now.configure(text=f"Now: {on}, {voltage} V, control: {control}")
