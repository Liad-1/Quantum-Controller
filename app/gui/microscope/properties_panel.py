"""
PropertiesPanel: the read side. Reads one instrument, or all of them, with
Instrument.read() and lists every property and its value.

The list always shows the session's latest values, so it also updates after
every write (each write reads its instrument back). Instruments that failed
to load are listed in red, with the error underneath.
"""

import tkinter as tk
from tkinter import ttk

from app.gui.microscope.base import ScopePanel
from app.hardware.microscope import INSTRUMENTS

ALL = "All instruments"


class PropertiesPanel(ScopePanel):
    def __init__(self, master, session):
        super().__init__(master, session, "Read")

        top = ttk.Frame(self)
        top.pack(fill="x")
        self.which = tk.StringVar(value=ALL)
        ttk.Combobox(top, textvariable=self.which, state="readonly", width=20,
                     values=[ALL] + [cls.label for cls in INSTRUMENTS]).pack(side="left")
        ttk.Button(top, text="Read", command=self._read).pack(side="left", padx=(6, 0))
        ttk.Button(top, text="Expand all", command=lambda: self._expand(True)).pack(
            side="right")
        ttk.Button(top, text="Collapse all", command=lambda: self._expand(False)).pack(
            side="right", padx=(0, 6))

        body = ttk.Frame(self)
        body.pack(fill="both", expand=True, pady=(8, 0))
        self.tree = ttk.Treeview(body, columns=("value",), selectmode="browse")
        self.tree.heading("#0", text="Instrument / property", anchor="w")
        self.tree.heading("value", text="Value", anchor="w")
        self.tree.column("#0", width=240, stretch=False)
        self.tree.column("value", width=300)
        self.tree.tag_configure("failed", foreground="#c0392b")
        scroll = ttk.Scrollbar(body, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.start()

    def _read(self):
        which = self.which.get()
        self.session.read(None if which == ALL else which)
        if which != ALL and self.tree.exists(which):
            self.tree.item(which, open=True)

    def _expand(self, open_):
        for item in self.tree.get_children():
            self.tree.item(item, open=open_)

    def refresh(self):
        tree, values = self.tree, self.session.values
        opened = {item for item in tree.get_children() if tree.item(item, "open")}
        top = tree.yview()[0]
        tree.delete(*tree.get_children())
        failed = self.session.failed
        for cls in INSTRUMENTS:
            label = cls.label
            if label in failed:
                tree.insert("", "end", iid=label, text=f"✗ {label}", values=("FAILED TO LOAD",),
                            open=True, tags=("failed",))
                for line in failed[label].splitlines() or [""]:
                    tree.insert(label, "end", text="Error", values=(line,), tags=("failed",))
                continue
            if label not in values:
                continue
            tree.insert("", "end", iid=label, text=label, open=label in opened)
            for prop, value in values[label].items():
                if isinstance(value, list):
                    value = ", ".join(map(str, value))
                tree.insert(label, "end", text=prop, values=(value,))
        tree.yview_moveto(top)  # keep the scroll position across updates
