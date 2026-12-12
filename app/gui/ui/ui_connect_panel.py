# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'connect_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QLabel,
    QPushButton, QSizePolicy, QWidget)

class Ui_ConnectPanel(object):
    def setupUi(self, ConnectPanel):
        if not ConnectPanel.objectName():
            ConnectPanel.setObjectName(u"ConnectPanel")
        self.grid = QGridLayout(ConnectPanel)
        self.grid.setObjectName(u"grid")
        self.deviceLabel = QLabel(ConnectPanel)
        self.deviceLabel.setObjectName(u"deviceLabel")

        self.grid.addWidget(self.deviceLabel, 0, 0, 1, 1)

        self.connectButton = QPushButton(ConnectPanel)
        self.connectButton.setObjectName(u"connectButton")

        self.grid.addWidget(self.connectButton, 0, 1, 1, 1)

        self.status = QLabel(ConnectPanel)
        self.status.setObjectName(u"status")
        self.status.setWordWrap(True)

        self.grid.addWidget(self.status, 1, 0, 1, 2)


        self.retranslateUi(ConnectPanel)

        QMetaObject.connectSlotsByName(ConnectPanel)
    # setupUi

    def retranslateUi(self, ConnectPanel):
        ConnectPanel.setTitle(QCoreApplication.translate("ConnectPanel", u"Connection", None))
        self.deviceLabel.setText(QCoreApplication.translate("ConnectPanel", u"Nikon TE2000 (COM4)", None))
        self.connectButton.setText(QCoreApplication.translate("ConnectPanel", u"Connect", None))
        self.status.setProperty(u"status", QCoreApplication.translate("ConnectPanel", u"muted", None))
        self.status.setText(QCoreApplication.translate("ConnectPanel", u"Not connected", None))
    # retranslateUi

