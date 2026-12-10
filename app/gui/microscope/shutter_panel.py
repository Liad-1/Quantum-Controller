"""
ShutterPanel: UniblitzShutter.write(open=..., shutter_number=...).
"""

import tkinter as tk
from tkinter import ttk

from app.gui.microscope.base import NOT_LOADED, ScopePanel, now_label

LABEL = "Uniblitz-Shutter"


class ShutterPanel(ScopePanel):
    def __init__(self, master, session):
        super().__init__(master, session, "Uniblitz shutter")

        ttk.Button(self, text="Open", width=6,
                   command=lambda: self.write(LABEL, open=True)).grid(row=0, column=0, sticky="w")
        ttk.Button(self, text="Close", width=6,
                   command=lambda: self.write(LABEL, open=False)).grid(row=0, column=1, sticky="w")

        ttk.Label(self, text="Shutter number").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.shutter_number = tk.StringVar()
        self.combo = ttk.Combobox(self, textvariable=self.shutter_number,
                                  state="readonly", width=5)
        self.combo.grid(row=1, column=1, sticky="w", pady=(6, 0))
        ttk.Button(self, text="Set", width=5, command=self._set_number).grid(
            row=1, column=2, padx=(6, 0), pady=(6, 0))

        self.now = now_label(self, row=2, column=0, columnspan=3, sticky="w", pady=(8, 0))
        self.start()

    def _set_number(self):
        number = self.number(self.shutter_number.get(), "Shutter number", kind=int)
        if number is not None:
            self.write(LABEL, shutter_number=number)

    def refresh(self):
        s = self.session
        if not s.connected:
            self.now.configure(text="Not connected.", style="Status.TLabel")
            return
        if LABEL in s.failed:
            self.now.configure(text=NOT_LOADED, style="Warn.TLabel")
            return
        self.now.configure(style="Status.TLabel")
        self.combo.configure(values=s.allowed(LABEL, "Shutter Number"))
        current = s.value(LABEL, "Shutter Number")
        if not self.shutter_number.get():
            self.shutter_number.set(current)
        state = {"1": "Open", "0": "Closed"}.get(s.value(LABEL, "State"), s.value(LABEL, "State"))
        self.now.configure(text=f"Now: {state}, shutter number {current}")
