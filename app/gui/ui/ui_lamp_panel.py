# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'lamp_panel.ui'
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
    QWidget)

class Ui_LampPanel(object):
    def setupUi(self, LampPanel):
        if not LampPanel.objectName():
            LampPanel.setObjectName(u"LampPanel")
        self.grid = QGridLayout(LampPanel)
        self.grid.setObjectName(u"grid")
        self.onButton = QPushButton(LampPanel)
        self.onButton.setObjectName(u"onButton")

        self.grid.addWidget(self.onButton, 0, 0, 1, 1)

        self.offButton = QPushButton(LampPanel)
        self.offButton.setObjectName(u"offButton")

        self.grid.addWidget(self.offButton, 0, 1, 1, 1)

        self.voltageLabel = QLabel(LampPanel)
        self.voltageLabel.setObjectName(u"voltageLabel")

        self.grid.addWidget(self.voltageLabel, 1, 0, 1, 1)

        self.voltage = QLineEdit(LampPanel)
        self.voltage.setObjectName(u"voltage")
        self.voltage.setMaximumWidth(70)

        self.grid.addWidget(self.voltage, 1, 1, 1, 1)

        self.voltageRange = QLabel(LampPanel)
        self.voltageRange.setObjectName(u"voltageRange")

        self.grid.addWidget(self.voltageRange, 1, 2, 1, 1)

        self.voltageSet = QPushButton(LampPanel)
        self.voltageSet.setObjectName(u"voltageSet")

        self.grid.addWidget(self.voltageSet, 1, 3, 1, 1)

        self.controlLabel = QLabel(LampPanel)
        self.controlLabel.setObjectName(u"controlLabel")

        self.grid.addWidget(self.controlLabel, 2, 0, 1, 1)

        self.control = QComboBox(LampPanel)
        self.control.setObjectName(u"control")

        self.grid.addWidget(self.control, 2, 1, 1, 2)

        self.controlSet = QPushButton(LampPanel)
        self.controlSet.setObjectName(u"controlSet")

        self.grid.addWidget(self.controlSet, 2, 3, 1, 1)

        self.now = QLabel(LampPanel)
        self.now.setObjectName(u"now")
        self.now.setWordWrap(True)

        self.grid.addWidget(self.now, 3, 0, 1, 4)


        self.retranslateUi(LampPanel)

        QMetaObject.connectSlotsByName(LampPanel)
    # setupUi

    def retranslateUi(self, LampPanel):
        LampPanel.setTitle(QCoreApplication.translate("LampPanel", u"Lamp", None))
        self.onButton.setText(QCoreApplication.translate("LampPanel", u"On", None))
        self.offButton.setText(QCoreApplication.translate("LampPanel", u"Off", None))
        self.voltageLabel.setText(QCoreApplication.translate("LampPanel", u"Voltage", None))
        self.voltageRange.setProperty(u"status", QCoreApplication.translate("LampPanel", u"muted", None))
        self.voltageRange.setText(QCoreApplication.translate("LampPanel", u"V", None))
        self.voltageSet.setText(QCoreApplication.translate("LampPanel", u"Set", None))
        self.controlLabel.setText(QCoreApplication.translate("LampPanel", u"Control", None))
        self.controlSet.setText(QCoreApplication.translate("LampPanel", u"Set", None))
        self.now.setProperty(u"status", QCoreApplication.translate("LampPanel", u"muted", None))
    # retranslateUi

