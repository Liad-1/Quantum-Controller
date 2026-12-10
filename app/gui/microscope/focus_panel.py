"""
FocusPanel: the focus drives and the Perfect Focus System.

  * Focus        - Focus.write(position=...) to go to a position or jog by a
                   typed amount, Focus.write(step_size_nm=...).
  * PFS offset   - PFSOffset.write(position=...).
  * Perfect Focus - PerfectFocus.write(on=...).
"""

import tkinter as tk
from tkinter import ttk

from app.gui.microscope.base import NOT_LOADED, ScopePanel, now_label, range_text

FOCUS, PFS_OFFSET, PFS = "Focus", "PFS-Offset", "PerfectFocus"
STEP_PROP = "FocusStepSize_(nm)"
DEFAULT_JOG_UM = "1"


class FocusPanel(ScopePanel):
    def __init__(self, master, session):
        super().__init__(master, session, "Focus")

        # --- Focus ------------------------------------------------------------
        ttk.Label(self, text="Go to").grid(row=0, column=0, sticky="w")
        self.target = tk.StringVar()
        entry = ttk.Entry(self, textvariable=self.target, width=10)
        entry.grid(row=0, column=1, sticky="w")
        entry.bind("<Return>", lambda e: self._go_to() or "break")
        ttk.Label(self, text="µm").grid(row=0, column=2, sticky="w", padx=4)
        ttk.Button(self, text="Move", width=6, command=self._go_to).grid(row=0, column=3)

        ttk.Label(self, text="Jog").grid(row=1, column=0, sticky="w", pady=(6, 0))
        self.jog = tk.StringVar(value=DEFAULT_JOG_UM)
        ttk.Entry(self, textvariable=self.jog, width=10).grid(
            row=1, column=1, sticky="w", pady=(6, 0))
        ttk.Label(self, text="µm").grid(row=1, column=2, sticky="w", padx=4, pady=(6, 0))
        jog_buttons = ttk.Frame(self)
        jog_buttons.grid(row=1, column=3, pady=(6, 0))
        ttk.Button(jog_buttons, text="−", width=3,
                   command=lambda: self._jog(-1)).pack(side="left")
        ttk.Button(jog_buttons, text="+", width=3,
                   command=lambda: self._jog(+1)).pack(side="left")

        ttk.Label(self, text="Step size").grid(row=2, column=0, sticky="w", pady=(6, 0))
        self.step = tk.StringVar()
        self.step_combo = ttk.Combobox(self, textvariable=self.step, state="readonly", width=8)
        self.step_combo.grid(row=2, column=1, sticky="w", pady=(6, 0))
        ttk.Label(self, text="nm").grid(row=2, column=2, sticky="w", padx=4, pady=(6, 0))
        ttk.Button(self, text="Set", width=6, command=self._set_step).grid(
            row=2, column=3, pady=(6, 0))

        self.focus_now = now_label(self, row=3, column=0, columnspan=4, sticky="w", pady=(6, 0))

        # --- PFS offset -------------------------------------------------------
        ttk.Separator(self).grid(row=4, column=0, columnspan=4, sticky="ew", pady=8)
        ttk.Label(self, text="PFS offset").grid(row=5, column=0, sticky="w")
        self.offset = tk.StringVar()
        offset_entry = ttk.Entry(self, textvariable=self.offset, width=10)
        offset_entry.grid(row=5, column=1, sticky="w")
        offset_entry.bind("<Return>", lambda e: self._set_offset() or "break")
        ttk.Button(self, text="Move", width=6, command=self._set_offset).grid(row=5, column=3)
        self.offset_now = now_label(self, row=6, column=0, columnspan=4, sticky="w", pady=(6, 0))

        # --- Perfect Focus ------------------------------------------------------
        ttk.Separator(self).grid(row=7, column=0, columnspan=4, sticky="ew", pady=8)
        ttk.Label(self, text="Perfect Focus").grid(row=8, column=0, sticky="w")
        pfs_buttons = ttk.Frame(self)
        pfs_buttons.grid(row=8, column=1, columnspan=3, sticky="w")
        ttk.Button(pfs_buttons, text="On", width=6,
                   command=lambda: self.write(PFS, on=True)).pack(side="left")
        ttk.Button(pfs_buttons, text="Off", width=6,
                   command=lambda: self.write(PFS, on=False)).pack(side="left")
        self.pfs_now = now_label(self, row=9, column=0, columnspan=4, sticky="w", pady=(6, 0))

        self.start()

    def _go_to(self):
        position = self.number(self.target.get(), "Focus position")
        if position is not None:
            self.write(FOCUS, position=position)

    def _jog(self, direction):
        amount = self.number(self.jog.get(), "Jog amount")
        if amount is None:
            return
        current = self.session.value(FOCUS, "Position_um", None)
        if current is None:
            return
        self.write(FOCUS, position=float(current) + direction * amount)

    def _set_step(self):
        step = self.number(self.step.get(), "Step size", kind=int)
        if step is not None:
            self.write(FOCUS, step_size_nm=step)

    def _set_offset(self):
        position = self.number(self.offset.get(), "PFS offset")
        if position is not None:
            self.write(PFS_OFFSET, position=position)

    def refresh(self):
        s = self.session
        if not s.connected:
            for label in (self.focus_now, self.offset_now, self.pfs_now):
                label.configure(text="")
            return
        for label, now in ((FOCUS, self.focus_now), (PFS_OFFSET, self.offset_now),
                           (PFS, self.pfs_now)):
            now.configure(style="Warn.TLabel" if label in s.failed else "Status.TLabel")
        self._refresh_focus(s)
        self._refresh_offset(s)
        self.pfs_now.configure(text=NOT_LOADED if PFS in s.failed
                               else f"Now: {s.value(PFS, 'State') or '?'}")

    def _refresh_focus(self, s):
        if FOCUS in s.failed:
            self.focus_now.configure(text=NOT_LOADED)
            return
        self.step_combo.configure(values=s.allowed(FOCUS, STEP_PROP))
        position = s.value(FOCUS, "Position_um", None)
        step = s.value(FOCUS, STEP_PROP)
        if not self.step.get():
            self.step.set(step)
        if not self.target.get() and position is not None:
            self.target.set(f"{position:g}")
        position_text = "?" if position is None else f"{position:.3f} µm"
        self.focus_now.configure(
            text=f"Now: {position_text}, step size {step} nm. "
                 f"Range: {range_text(*s.limits(FOCUS, 'Position_um'), ' µm')}")

    def _refresh_offset(self, s):
        if PFS_OFFSET in s.failed:
            self.offset_now.configure(text=NOT_LOADED)
            return
        offset = s.value(PFS_OFFSET, "Position_um", None)
        if not self.offset.get() and offset is not None:
            self.offset.set(f"{offset:g}")
        offset_text = "?" if offset is None else f"{offset:.3f}"
        self.offset_now.configure(
            text=f"Now: {offset_text}. "
                 f"Range: {range_text(*s.limits(PFS_OFFSET, 'Position_um'))}")
