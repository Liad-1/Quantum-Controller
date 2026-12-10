"""
ConnectPanel: connect to the microscope through Micro-Manager and disconnect.
Instruments that fail to load are named in the status line (and marked in
the Read panel); the others can still be used.
"""

from tkinter import ttk

from app.config import MM_CONFIG


class ConnectPanel(ttk.LabelFrame):
    def __init__(self, master, session):
        super().__init__(master, text="Connection", padding=10)
        self.session = session

        ttk.Label(self, text="Nikon TE2000 (COM4)").grid(row=0, column=0, sticky="w")
        self.connect_button = ttk.Button(self, text="Connect", command=self._toggle)
        self.connect_button.grid(row=0, column=1, padx=(6, 0), sticky="e")

        self.status = ttk.Label(self, text="Not connected", style="Status.TLabel",
                                wraplength=320, justify="left")
        self.status.grid(row=1, column=0, columnspan=2, sticky="w", pady=(8, 0))
        self.columnconfigure(0, weight=1)

        session.subscribe(self._update)
        self._update()

    def _toggle(self):
        if self.session.connected:
            self.disconnect()
        else:
            self.connect()

    def connect(self):
        self._set_status(f"Connecting… (loading {MM_CONFIG})")

        def done():
            failed = self.session.failed
            loaded = len(self.session.scope.instruments)
            if failed:
                self._set_status(f"Connected: {loaded} instruments loaded. "
                                 f"Failed to load: {', '.join(failed)} "
                                 "(see the Read panel).", warn=True)
            else:
                self._set_status(f"Connected: all {loaded} instruments loaded.")

        def failed(err):
            self._set_status(f"Could not connect to the microscope: {err}", warn=True)

        self.session.open(done, failed)

    def disconnect(self):
        try:
            self.session.close()
        except Exception as err:
            self._set_status(f"Error while disconnecting: {err}", warn=True)
        else:
            self._set_status("Not connected")

    def _set_status(self, text, warn=False):
        self.status.configure(text=text, style="Warn.TLabel" if warn else "Status.TLabel")

    def _update(self):
        s = self.session
        self.connect_button.configure(text="Disconnect" if s.connected else "Connect")
        self.connect_button.state(["disabled"] if s.busy else ["!disabled"])
