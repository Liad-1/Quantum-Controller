# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'device_panel.ui'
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
    QLabel, QPushButton, QSizePolicy, QWidget)

class Ui_DevicePanel(object):
    def setupUi(self, DevicePanel):
        if not DevicePanel.objectName():
            DevicePanel.setObjectName(u"DevicePanel")
        self.grid = QGridLayout(DevicePanel)
        self.grid.setObjectName(u"grid")
        self.device = QComboBox(DevicePanel)
        self.device.setObjectName(u"device")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(1)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.device.sizePolicy().hasHeightForWidth())
        self.device.setSizePolicy(sizePolicy)

        self.grid.addWidget(self.device, 0, 0, 1, 1)

        self.refreshButton = QPushButton(DevicePanel)
        self.refreshButton.setObjectName(u"refreshButton")

        self.grid.addWidget(self.refreshButton, 0, 1, 1, 1)

        self.connectButton = QPushButton(DevicePanel)
        self.connectButton.setObjectName(u"connectButton")

        self.grid.addWidget(self.connectButton, 0, 2, 1, 1)

        self.status = QLabel(DevicePanel)
        self.status.setObjectName(u"status")
        self.status.setWordWrap(True)

        self.grid.addWidget(self.status, 1, 0, 1, 3)


        self.retranslateUi(DevicePanel)

        QMetaObject.connectSlotsByName(DevicePanel)
    # setupUi

    def retranslateUi(self, DevicePanel):
        DevicePanel.setTitle(QCoreApplication.translate("DevicePanel", u"Device", None))
        self.refreshButton.setText(QCoreApplication.translate("DevicePanel", u"Refresh", None))
        self.connectButton.setText(QCoreApplication.translate("DevicePanel", u"Connect", None))
        self.status.setProperty(u"status", QCoreApplication.translate("DevicePanel", u"muted", None))
        self.status.setText(QCoreApplication.translate("DevicePanel", u"Not connected", None))
    # retranslateUi

