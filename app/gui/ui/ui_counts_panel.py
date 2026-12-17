# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'counts_panel.ui'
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
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_CountsPanel(object):
    def setupUi(self, CountsPanel):
        if not CountsPanel.objectName():
            CountsPanel.setObjectName(u"CountsPanel")
        self.panelLayout = QVBoxLayout(CountsPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.inputs = QWidget(CountsPanel)
        self.inputs.setObjectName(u"inputs")
        self.grid = QGridLayout(self.inputs)
        self.grid.setObjectName(u"grid")
        self.grid.setContentsMargins(0, 0, 0, 0)
        self.channelLabel = QLabel(self.inputs)
        self.channelLabel.setObjectName(u"channelLabel")

        self.grid.addWidget(self.channelLabel, 0, 0, 1, 1)

        self.channel = QComboBox(self.inputs)
        self.channel.setObjectName(u"channel")

        self.grid.addWidget(self.channel, 0, 1, 1, 1)

        self.binwidthLabel = QLabel(self.inputs)
        self.binwidthLabel.setObjectName(u"binwidthLabel")

        self.grid.addWidget(self.binwidthLabel, 1, 0, 1, 1)

        self.binwidth = QLineEdit(self.inputs)
        self.binwidth.setObjectName(u"binwidth")

        self.grid.addWidget(self.binwidth, 1, 1, 1, 1)

        self.windowLabel = QLabel(self.inputs)
        self.windowLabel.setObjectName(u"windowLabel")

        self.grid.addWidget(self.windowLabel, 2, 0, 1, 1)

        self.window = QLineEdit(self.inputs)
        self.window.setObjectName(u"window")

        self.grid.addWidget(self.window, 2, 1, 1, 1)


        self.panelLayout.addWidget(self.inputs)

        self.startButton = QPushButton(CountsPanel)
        self.startButton.setObjectName(u"startButton")

        self.panelLayout.addWidget(self.startButton)


        self.retranslateUi(CountsPanel)

        QMetaObject.connectSlotsByName(CountsPanel)
    # setupUi

    def retranslateUi(self, CountsPanel):
        CountsPanel.setTitle(QCoreApplication.translate("CountsPanel", u"Live count rate", None))
        self.channelLabel.setText(QCoreApplication.translate("CountsPanel", u"Channel", None))
        self.binwidthLabel.setText(QCoreApplication.translate("CountsPanel", u"Bin width (ms)", None))
        self.binwidth.setText(QCoreApplication.translate("CountsPanel", u"10", None))
        self.windowLabel.setText(QCoreApplication.translate("CountsPanel", u"Time window (s)", None))
        self.window.setText(QCoreApplication.translate("CountsPanel", u"10", None))
        self.startButton.setText(QCoreApplication.translate("CountsPanel", u"Start", None))
    # retranslateUi

