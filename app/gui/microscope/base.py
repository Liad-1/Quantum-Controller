"""
ScopePanel: base for the MicroScope panels. Greys its inputs out while the
session is not ready, and calls refresh() after every session change so the
panel can show the current values.
"""

from tkinter import ttk

from app.gui.microscope.session import show_error

INPUTS = (ttk.Button, ttk.Entry, ttk.Combobox, ttk.Spinbox,
          ttk.Checkbutton, ttk.Radiobutton)


class ScopePanel(ttk.LabelFrame):
    def __init__(self, master, session, text):
        super().__init__(master, text=text, padding=10)
        self.session = session

    def start(self):
        """Call at the end of the subclass __init__, once the widgets exist."""
        self.session.subscribe(self._update)
        self._update()

    def _update(self):
        state = ["!disabled"] if self.session.ready else ["disabled"]
        for child in descendants(self):
            if isinstance(child, INPUTS):
                child.state(state)
        self.refresh()

    def refresh(self):
        """Show the session's current values (override)."""

    def write(self, label, /, **kwargs):
        self.session.write(label, **kwargs)

    @staticmethod
    def number(text, name, kind=float):
        """Parse a typed number; shows an error and returns None if invalid."""
        try:
            return kind(text.strip())
        except ValueError:
            what = "a whole number" if kind is int else "a number"
            show_error(ValueError(f"{name} must be {what}, got {text!r}."))
            return None


NOT_LOADED = "Not loaded (see the Read panel)."


def now_label(master, **grid):
    label = ttk.Label(master, text="", style="Status.TLabel",
                      wraplength=320, justify="left")
    label.grid(**grid)
    return label


def range_text(lo, hi, unit=""):
    if lo is None and hi is None:
        return "no limit"
    lo_text = "–∞" if lo is None else f"{lo:g}"
    hi_text = "∞" if hi is None else f"{hi:g}"
    return f"{lo_text} to {hi_text}{unit}"


def descendants(widget):
    for child in widget.winfo_children():
        yield child
        yield from descendants(child)
