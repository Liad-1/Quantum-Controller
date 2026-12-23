# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coolled_channel_panel.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QGridLayout,
    QGroupBox, QLabel, QPushButton, QSizePolicy,
    QSlider, QSpinBox, QWidget)

class Ui_CoolLEDChannelPanel(object):
    def setupUi(self, CoolLEDChannelPanel):
        if not CoolLEDChannelPanel.objectName():
            CoolLEDChannelPanel.setObjectName(u"CoolLEDChannelPanel")
        self.grid = QGridLayout(CoolLEDChannelPanel)
        self.grid.setObjectName(u"grid")
        self.wavelengthLabel = QLabel(CoolLEDChannelPanel)
        self.wavelengthLabel.setObjectName(u"wavelengthLabel")

        self.grid.addWidget(self.wavelengthLabel, 0, 0, 1, 1)

        self.wavelength = QComboBox(CoolLEDChannelPanel)
        self.wavelength.setObjectName(u"wavelength")

        self.grid.addWidget(self.wavelength, 0, 1, 1, 1)

        self.loadButton = QPushButton(CoolLEDChannelPanel)
        self.loadButton.setObjectName(u"loadButton")

        self.grid.addWidget(self.loadButton, 0, 2, 1, 1)

        self.levelLabel = QLabel(CoolLEDChannelPanel)
        self.levelLabel.setObjectName(u"levelLabel")

        self.grid.addWidget(self.levelLabel, 1, 0, 1, 1)

        self.levelSlider = QSlider(CoolLEDChannelPanel)
        self.levelSlider.setObjectName(u"levelSlider")
        self.levelSlider.setMaximum(100)
        self.levelSlider.setOrientation(Qt.Orientation.Horizontal)

        self.grid.addWidget(self.levelSlider, 1, 1, 1, 1)

        self.level = QSpinBox(CoolLEDChannelPanel)
        self.level.setObjectName(u"level")
        self.level.setMaximum(100)
        self.level.setKeyboardTracking(False)

        self.grid.addWidget(self.level, 1, 2, 1, 1)

        self.onButton = QPushButton(CoolLEDChannelPanel)
        self.onButton.setObjectName(u"onButton")

        self.grid.addWidget(self.onButton, 2, 1, 1, 1)

        self.offButton = QPushButton(CoolLEDChannelPanel)
        self.offButton.setObjectName(u"offButton")

        self.grid.addWidget(self.offButton, 2, 2, 1, 1)

        self.selected = QCheckBox(CoolLEDChannelPanel)
        self.selected.setObjectName(u"selected")

        self.grid.addWidget(self.selected, 3, 0, 1, 3)

        self.analogue = QCheckBox(CoolLEDChannelPanel)
        self.analogue.setObjectName(u"analogue")

        self.grid.addWidget(self.analogue, 4, 0, 1, 3)

        self.now = QLabel(CoolLEDChannelPanel)
        self.now.setObjectName(u"now")
        self.now.setWordWrap(True)

        self.grid.addWidget(self.now, 5, 0, 1, 3)


        self.retranslateUi(CoolLEDChannelPanel)

        QMetaObject.connectSlotsByName(CoolLEDChannelPanel)
    # setupUi

    def retranslateUi(self, CoolLEDChannelPanel):
        CoolLEDChannelPanel.setTitle(QCoreApplication.translate("CoolLEDChannelPanel", u"Channel", None))
        self.wavelengthLabel.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"LED", None))
#if QT_CONFIG(tooltip)
        self.wavelength.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"The four LEDs this channel can use. Choose one, then press Use this LED.", None))
#endif // QT_CONFIG(tooltip)
        self.loadButton.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"Use this LED", None))
#if QT_CONFIG(tooltip)
        self.loadButton.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"Switch the channel to the LED chosen on the left (takes up to 2 s).", None))
#endif // QT_CONFIG(tooltip)
        self.levelLabel.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"Intensity", None))
#if QT_CONFIG(tooltip)
        self.levelSlider.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"Brightness of this channel, set when you let go of the slider.", None))
#endif // QT_CONFIG(tooltip)
        self.level.setSuffix(QCoreApplication.translate("CoolLEDChannelPanel", u" %", None))
#if QT_CONFIG(tooltip)
        self.level.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"Brightness of this channel: type a value and press Enter.", None))
#endif // QT_CONFIG(tooltip)
        self.onButton.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"Turn on", None))
#if QT_CONFIG(tooltip)
        self.onButton.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"Light this channel at the intensity above.", None))
#endif // QT_CONFIG(tooltip)
        self.offButton.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"Turn off", None))
        self.selected.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"Switched by the \"all selected\" buttons", None))
#if QT_CONFIG(tooltip)
        self.selected.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"Selected channels are the ones Turn on / off all selected, the Control Pod's on/off button and the global TTL input switch. Turning a channel on selects it.", None))
#endif // QT_CONFIG(tooltip)
        self.analogue.setText(QCoreApplication.translate("CoolLEDChannelPanel", u"Intensity from the 0-10 V analogue input", None))
#if QT_CONFIG(tooltip)
        self.analogue.setToolTip(QCoreApplication.translate("CoolLEDChannelPanel", u"Ticked: this channel's intensity follows the voltage on its analogue input on the rear connector (0 V = 0%, 10 V = 100%).", None))
#endif // QT_CONFIG(tooltip)
        self.now.setProperty(u"status", QCoreApplication.translate("CoolLEDChannelPanel", u"muted", None))
    # retranslateUi

