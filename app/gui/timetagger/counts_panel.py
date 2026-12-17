"""
CountsPanel: live count rate of one input channel.
Layout: app/gui/ui/counts_panel.ui.
"""

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QGroupBox

from app.gui.qtbase import show_error
from app.gui.ui.ui_counts_panel import Ui_CountsPanel
from app.theme import BLUE

REDRAW_MS = 100


class CountsPanel(QGroupBox):
    def __init__(self, session, figure, canvas, parent=None):
        """figure, canvas : where the count rate is plotted"""
        super().__init__(parent)
        self.ui = ui = Ui_CountsPanel()
        ui.setupUi(self)
        self.session = session
        self.canvas = canvas
        self.running = False
        self._device = None  # the tagger whose channels are listed

        self.ax = figure.add_subplot()
        (self.line,) = self.ax.plot([], [], color=BLUE)
        self.ax.set_xlabel("time [s]")
        self.ax.set_ylabel("count rate [counts/s]")
        self.ax.set_title("Connect a Time Tagger and press Start")
        self.ax.grid(True, alpha=0.3)

        self._timer = QTimer(self)
        self._timer.setInterval(REDRAW_MS)
        self._timer.timeout.connect(self._draw)
        ui.startButton.clicked.connect(self._toggle)
        session.closing.connect(self.stop)
        session.subscribe(self._update)
        self._update()

    def _toggle(self):
        if self.running:
            self.stop()
        else:
            self.start()

    def start(self):
        ui = self.ui
        try:
            binwidth_ms, window_s = float(ui.binwidth.text()), float(ui.window.text())
        except ValueError:
            show_error("Invalid input", "Bin width and time window must be numbers.", self)
            return
        self._shown_channel = int(ui.channel.currentText())
        try:
            self.session.device.start_counts(self._shown_channel, binwidth_ms, window_s)
        except ValueError as err:
            show_error("Invalid input", err, self)
            return
        except Exception as err:
            show_error("Time Tagger error", err, self)
            return
        self.running = True
        self._timer.start()
        self._update()

    def stop(self):
        if not self.running:
            return
        self.running = False
        self._timer.stop()
        self._update()
        try:
            self.session.device.stop_counts()
        except Exception as err:
            show_error("Time Tagger error", err, self)

    def _draw(self):
        if not self.isVisible():  # another page is shown; counting goes on
            return
        try:
            t, rate = self.session.device.counts()
        except Exception as err:
            self.stop()  # first: the error box must not be shown on every tick
            show_error("Time Tagger error", err, self)
            return
        self.line.set_data(t, rate)
        top = rate.max()
        self.ax.set_xlim(t[0], t[-1])
        self.ax.set_ylim(0, top * 1.1 if top > 0 else 1)
        self.ax.set_title(f"Channel {self._shown_channel}: {rate[-1]:,.0f} counts/s")
        self.canvas.draw_idle()

    def _update(self):
        ui, device = self.ui, self.session.device
        if device is not self._device:
            self._device = device
            ui.channel.clear()
            if device is not None:
                ui.channel.addItems([str(c) for c in device.channels])
        ui.inputs.setEnabled(device is not None and not self.running)
        ui.startButton.setEnabled(device is not None)
        ui.startButton.setText("Stop" if self.running else "Start")
