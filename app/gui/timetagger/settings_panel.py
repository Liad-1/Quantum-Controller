"""
SettingsPanel: the input channel and its trigger level and test signal, and
the optional second channel. The CountsPanel counts both.
Layout: app/gui/ui/tagger_settings_panel.ui.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QGroupBox

from app.gui.qtbase import show_error
from app.gui.ui.ui_tagger_settings_panel import Ui_TaggerSettingsPanel


class SettingsPanel(QGroupBox):
    second_toggled = Signal(bool)  # the user chose a second channel, or Off

    def __init__(self, session, parent=None):
        super().__init__(parent)
        self.ui = ui = Ui_TaggerSettingsPanel()
        ui.setupUi(self)
        self.session = session
        self._device = None  # the tagger whose channels are listed
        ui.channel.activated.connect(lambda _index: self._show_channel())
        ui.secondChannel.activated.connect(lambda index: self.second_toggled.emit(index > 0))
        ui.trigger.returnPressed.connect(self._set_trigger)
        ui.testSignal.clicked.connect(self._set_test_signal)
        session.subscribe(self._update)
        self._update()

    def _update(self):
        device = self.session.device
        self.setEnabled(device is not None and not self.session.counting
                        and not self.session.imaging)
        if device is self._device:
            return
        self._device = device
        self.ui.channel.clear()
        while self.ui.secondChannel.count() > 1:  # all but Off
            self.ui.secondChannel.removeItem(1)
        if device is not None:
            channels = [str(c) for c in device.channels]
            self.ui.channel.addItems(channels)
            self.ui.secondChannel.addItems(channels)
        self._show_channel()

    def showEvent(self, event):
        super().showEvent(event)
        self._show_channel()  # the Imaging page may have set the pulse channel's level

    def channel(self):
        """The selected input channel."""
        return int(self.ui.channel.currentText())

    def channels(self):
        """The channels to count: the selected one, then the second one if it is on."""
        channels = [self.channel()]
        if self.ui.secondChannel.currentIndex() > 0:  # 0 = Off
            channels.append(int(self.ui.secondChannel.currentText()))
        return channels

    def _show_channel(self):
        """Show what the tagger is really set to."""
        level, test = "", False
        if self._device is not None:
            try:
                level = f"{self._device.trigger_level(self.channel()):g}"
                test = self._device.test_signal(self.channel())
            except Exception as err:
                show_error("Time Tagger error", err, self)
        self.ui.trigger.setText(level)
        self.ui.testSignal.setChecked(test)

    def _set_trigger(self):
        try:
            volts = float(self.ui.trigger.text())
        except ValueError:
            show_error("Invalid input", "The trigger level must be a number in V, e.g. 0.5.", self)
            return
        self._apply(lambda: self._device.set_trigger_level(self.channel(), volts))

    def _set_test_signal(self, on):
        self._apply(lambda: self._device.set_test_signal(self.channel(), on))

    def _apply(self, action):
        try:
            action()
        except ValueError as err:
            show_error("Invalid input", err, self)
        except Exception as err:
            show_error("Time Tagger error", err, self)
        self._show_channel()
