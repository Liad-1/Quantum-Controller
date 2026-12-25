"""
CountsPanel: live count rate of the one or two input channels chosen in the
SettingsPanel, plotted one under the other.
Layout: app/gui/ui/counts_panel.ui.
"""

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QGroupBox

from app.gui.qtbase import show_error
from app.gui.ui.ui_counts_panel import Ui_CountsPanel
from app import theme

REDRAW_MS = 100


class CountsPanel(QGroupBox):
    def __init__(self, session, channels, figure, canvas, parent=None):
        """
        channels() : the one or two input channels to count
        figure, canvas : where the count rate is plotted
        """
        super().__init__(parent)
        self.ui = ui = Ui_CountsPanel()
        ui.setupUi(self)
        self.session = session
        self._channels = channels
        self.figure, self.canvas = figure, canvas
        self.axes, self.lines = [], []  # one per plotted channel, top to bottom
        self._set_plots(1)
        self.axes[0].set_title("Connect a Time Tagger and press Start")

        self._timer = QTimer(self)
        self._timer.setInterval(REDRAW_MS)
        self._timer.timeout.connect(self._draw)
        ui.startButton.clicked.connect(self._toggle)
        session.closing.connect(self.stop)
        session.subscribe(self._update)
        self._update()

    @property
    def running(self):
        return self.session.counting

    def show_second(self, on):
        """Show an empty plot for a second channel, or remove it."""
        self._set_plots(2 if on else 1)

    def _set_plots(self, count):
        """Show `count` empty plots, one under the other; does nothing if it already does."""
        if count == len(self.axes):
            return
        self.figure.clear()
        self.axes = list(self.figure.subplots(count, 1, sharex=True, squeeze=False)[:, 0])
        self.lines = []
        for ax, color in zip(self.axes, (theme.BLUE, theme.CORAL)):
            self.lines += ax.plot([], [], color=color)
            ax.set_ylabel("count rate [counts/s]")
            ax.grid(True, alpha=0.3)
        self.axes[-1].set_xlabel("time [s]")
        self.canvas.toolbar.update()  # its zoom history is of the plots just removed
        self.canvas.draw_idle()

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
        channels = self._channels()
        if len(set(channels)) < len(channels):
            show_error("Invalid input", "The second channel must differ from the first.", self)
            return
        try:
            self.session.device.start_counts(channels, binwidth_ms, window_s)
        except ValueError as err:
            show_error("Invalid input", err, self)
            return
        except Exception as err:
            show_error("Time Tagger error", err, self)
            return
        self._shown_channels = channels
        self._set_plots(len(channels))
        self._timer.start()
        self.session.set_counting(True)

    def stop(self):
        if not self.running:
            return
        self._timer.stop()
        self.session.set_counting(False)
        try:
            self.session.device.stop_counts()
        except Exception as err:
            show_error("Time Tagger error", err, self)

    def _draw(self):
        if not self.isVisible():  # another page is shown; counting goes on
            return
        try:
            t, rates = self.session.device.counts()
        except Exception as err:
            self.stop()  # first: the error box must not be shown on every tick
            show_error("Time Tagger error", err, self)
            return
        for ax, line, channel, rate in zip(self.axes, self.lines, self._shown_channels, rates):
            line.set_data(t, rate)
            top = rate.max()
            ax.set_xlim(t[0], t[-1])
            ax.set_ylim(0, top * 1.1 if top > 0 else 1)
            ax.set_title(f"Channel {channel}: {rate[-1]:,.0f} counts/s")
        self.canvas.draw_idle()

    def _update(self):
        ui, device = self.ui, self.session.device
        ui.inputs.setEnabled(device is not None and not self.running)
        ui.startButton.setEnabled(device is not None)
        ui.startButton.setText("Stop" if self.running else "Start")
