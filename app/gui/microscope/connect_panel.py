"""
ConnectPanel: connect to the microscope through Micro-Manager and disconnect.
Instruments that fail to load are named in the status line (and in the Read
panel); the others can still be used.
Layout: app/gui/ui/connect_panel.ui.
"""

from PySide6.QtWidgets import QGroupBox

from app.config import MM_CONFIG
from app.gui.qtbase import set_status
from app.gui.ui.ui_connect_panel import Ui_ConnectPanel


class ConnectPanel(QGroupBox):
    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.ui = Ui_ConnectPanel()
        self.ui.setupUi(self)
        self.session = session
        self.ui.connectButton.clicked.connect(self._toggle)
        session.subscribe(self._update)
        self._update()

    def _toggle(self):
        if self.session.connected:
            self.disconnect()
        else:
            self.connect()

    def connect(self, on_finished=lambda: None, port=None):
        """on_finished() is called once connected or failed. port: see
        ScopeSession.open."""
        self._set_status("Looking for the microscope on the COM ports…" if port is None
                         else f"Connecting… (loading {MM_CONFIG})")

        def done():
            failed = self.session.failed
            scope = self.session.scope
            loaded = len(scope.instruments)
            where = f" on {scope.port}" if scope.port else ""
            if failed:
                self._set_status(f"Connected{where}: {loaded} instruments loaded. "
                                 f"Failed to load: {', '.join(failed)} "
                                 "(see the Read panel).", warn=True)
            else:
                self._set_status(f"Connected{where}: all {loaded} instruments loaded.")
            on_finished()

        def failed(err):
            self._set_status(f"Could not connect to the microscope: {err}", warn=True)
            on_finished()

        self.session.open(done, failed, port)

    def disconnect(self):
        try:
            self.session.close()
        except Exception as err:
            self._set_status(f"Error while disconnecting: {err}", warn=True)
        else:
            self._set_status("Not connected")

    def _set_status(self, text, warn=False):
        set_status(self.ui.status, text, warn)

    def _update(self):
        s = self.session
        self.ui.connectButton.setText("Disconnect" if s.connected else "Connect")
        self.ui.connectButton.setEnabled(not s.busy)
