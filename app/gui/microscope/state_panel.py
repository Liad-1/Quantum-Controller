"""
StatePanel: the turrets / switches with numbered, named positions
(Nosepiece, OpticalPath, FilterBlock). Each row moves one device either by
name, StateDevice.write(label=...), or by number, StateDevice.write(state=...).
"""

import tkinter as tk
from tkinter import ttk

from app.gui.microscope.base import ScopePanel

DEVICES = ("Nosepiece", "OpticalPath", "FilterBlock")


class StatePanel(ScopePanel):
    def __init__(self, master, session):
        super().__init__(master, session, "Turrets")
        self.rows = {}

        for col, text in enumerate(("", "Position name", "", "Number", "", "Now")):
            ttk.Label(self, text=text, style="Status.TLabel").grid(row=0, column=col, sticky="w")
        for row, label in enumerate(DEVICES, start=1):
            ttk.Label(self, text=label).grid(row=row, column=0, sticky="w", pady=2, padx=(0, 6))

            name = tk.StringVar()
            combo = ttk.Combobox(self, textvariable=name, state="readonly", width=20)
            combo.grid(row=row, column=1, sticky="w", pady=2)
            ttk.Button(self, text="Go", width=4,
                       command=lambda l=label, v=name: self.write(l, label=v.get())).grid(
                row=row, column=2, padx=(4, 10), pady=2)

            number = tk.StringVar()
            spin = ttk.Spinbox(self, textvariable=number, from_=0, to=0, width=4)
            spin.grid(row=row, column=3, sticky="w", pady=2)
            ttk.Button(self, text="Go", width=4,
                       command=lambda l=label, v=number: self._go_number(l, v)).grid(
                row=row, column=4, padx=(4, 10), pady=2)

            now = ttk.Label(self, text="", style="Status.TLabel", width=24)
            now.grid(row=row, column=5, sticky="w", pady=2)
            self.rows[label] = (name, combo, number, spin, now)

        self.start()

    def _go_number(self, label, var):
        state = self.number(var.get(), f"{label} number", kind=int)
        if state is not None:
            self.write(label, state=state)

    def refresh(self):
        s = self.session
        for label, (name, combo, number, spin, now) in self.rows.items():
            if not s.connected:
                now.configure(text="", style="Status.TLabel")
                continue
            if label in s.failed:
                now.configure(text="Not loaded", style="Warn.TLabel")
                continue
            now.configure(style="Status.TLabel")
            names = s.value(label, "AllLabels", [])
            combo.configure(values=names)
            spin.configure(to=max(len(names) - 1, 0))
            state, current = s.value(label, "State"), s.value(label, "Label")
            if not name.get():
                name.set(current)
            if not number.get():
                number.set(state)
            now.configure(text=f"{state}: {current}")
