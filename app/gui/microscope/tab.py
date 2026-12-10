"""
MicroScope tab: lays out the connection and write panels around one shared
ScopeSession, with the property list (read side) on the right.
"""

from tkinter import ttk

from app.gui.microscope.connect_panel import ConnectPanel
from app.gui.microscope.focus_panel import FocusPanel
from app.gui.microscope.lamp_panel import LampPanel
from app.gui.microscope.properties_panel import PropertiesPanel
from app.gui.microscope.session import ScopeSession
from app.gui.microscope.shutter_panel import ShutterPanel
from app.gui.microscope.state_panel import StatePanel


class MicroscopeTab(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.session = ScopeSession(self)

        controls = ttk.Frame(self, padding=12)
        controls.pack(side="left", fill="y")
        left = ttk.Frame(controls)
        left.pack(side="left", fill="y", anchor="n")
        right = ttk.Frame(controls)
        right.pack(side="left", fill="y", anchor="n", padx=(12, 0))

        self.connect_panel = ConnectPanel(left, self.session)
        for panel in (self.connect_panel,
                      LampPanel(left, self.session),
                      ShutterPanel(left, self.session),
                      StatePanel(right, self.session),
                      FocusPanel(right, self.session)):
            panel.pack(fill="x", pady=4)

        read_frame = ttk.Frame(self, padding=(0, 12, 12, 12))
        read_frame.pack(side="right", fill="both", expand=True)
        PropertiesPanel(read_frame, self.session).pack(fill="both", expand=True, pady=4)

        # Connect once the window is up (loading the config takes a few seconds)
        self.after(200, self.connect_panel.connect)

    def shutdown(self):
        """Let a running call finish, then unload the devices (frees COM4)."""
        self.session.wait()
        self.connect_panel.disconnect()
