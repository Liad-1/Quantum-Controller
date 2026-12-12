# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'channel_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QGroupBox,
    QLabel, QLineEdit, QSizePolicy, QWidget)

class Ui_ChannelPanel(object):
    def setupUi(self, ChannelPanel):
        if not ChannelPanel.objectName():
            ChannelPanel.setObjectName(u"ChannelPanel")
        self.grid = QGridLayout(ChannelPanel)
        self.grid.setObjectName(u"grid")
        self.signalLabel = QLabel(ChannelPanel)
        self.signalLabel.setObjectName(u"signalLabel")

        self.grid.addWidget(self.signalLabel, 0, 0, 1, 1)

        self.signal = QComboBox(ChannelPanel)
        self.signal.setObjectName(u"signal")

        self.grid.addWidget(self.signal, 0, 1, 1, 2)

        self.amplitudeLabel = QLabel(ChannelPanel)
        self.amplitudeLabel.setObjectName(u"amplitudeLabel")

        self.grid.addWidget(self.amplitudeLabel, 1, 0, 1, 1)

        self.amplitude = QLineEdit(ChannelPanel)
        self.amplitude.setObjectName(u"amplitude")
        self.amplitude.setMaximumWidth(90)

        self.grid.addWidget(self.amplitude, 1, 1, 1, 1)

        self.amplitudeUnit = QLabel(ChannelPanel)
        self.amplitudeUnit.setObjectName(u"amplitudeUnit")

        self.grid.addWidget(self.amplitudeUnit, 1, 2, 1, 1)

        self.frequencyLabel = QLabel(ChannelPanel)
        self.frequencyLabel.setObjectName(u"frequencyLabel")

        self.grid.addWidget(self.frequencyLabel, 2, 0, 1, 1)

        self.frequency = QLineEdit(ChannelPanel)
        self.frequency.setObjectName(u"frequency")
        self.frequency.setMaximumWidth(90)

        self.grid.addWidget(self.frequency, 2, 1, 1, 1)

        self.frequencyUnit = QLabel(ChannelPanel)
        self.frequencyUnit.setObjectName(u"frequencyUnit")

        self.grid.addWidget(self.frequencyUnit, 2, 2, 1, 1)

        self.offsetLabel = QLabel(ChannelPanel)
        self.offsetLabel.setObjectName(u"offsetLabel")

        self.grid.addWidget(self.offsetLabel, 3, 0, 1, 1)

        self.offset = QLineEdit(ChannelPanel)
        self.offset.setObjectName(u"offset")
        self.offset.setMaximumWidth(90)

        self.grid.addWidget(self.offset, 3, 1, 1, 1)

        self.offsetUnit = QLabel(ChannelPanel)
        self.offsetUnit.setObjectName(u"offsetUnit")

        self.grid.addWidget(self.offsetUnit, 3, 2, 1, 1)


        self.retranslateUi(ChannelPanel)

        QMetaObject.connectSlotsByName(ChannelPanel)
    # setupUi

    def retranslateUi(self, ChannelPanel):
        ChannelPanel.setTitle(QCoreApplication.translate("ChannelPanel", u"Channel", None))
        self.signalLabel.setText(QCoreApplication.translate("ChannelPanel", u"Signal", None))
        self.amplitudeLabel.setText(QCoreApplication.translate("ChannelPanel", u"Amplitude", None))
        self.amplitude.setText(QCoreApplication.translate("ChannelPanel", u"0.1", None))
        self.amplitudeUnit.setText(QCoreApplication.translate("ChannelPanel", u"V", None))
        self.frequencyLabel.setText(QCoreApplication.translate("ChannelPanel", u"Frequency", None))
        self.frequency.setText(QCoreApplication.translate("ChannelPanel", u"1", None))
        self.frequencyUnit.setText(QCoreApplication.translate("ChannelPanel", u"Hz", None))
        self.offsetLabel.setText(QCoreApplication.translate("ChannelPanel", u"Offset", None))
        self.offset.setText(QCoreApplication.translate("ChannelPanel", u"0", None))
        self.offsetUnit.setText(QCoreApplication.translate("ChannelPanel", u"V", None))
    # retranslateUi

