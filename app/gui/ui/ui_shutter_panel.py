# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'shutter_panel.ui'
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

class Ui_ShutterPanel(object):
    def setupUi(self, ShutterPanel):
        if not ShutterPanel.objectName():
            ShutterPanel.setObjectName(u"ShutterPanel")
        self.grid = QGridLayout(ShutterPanel)
        self.grid.setObjectName(u"grid")
        self.openButton = QPushButton(ShutterPanel)
        self.openButton.setObjectName(u"openButton")

        self.grid.addWidget(self.openButton, 0, 0, 1, 1)

        self.closeButton = QPushButton(ShutterPanel)
        self.closeButton.setObjectName(u"closeButton")

        self.grid.addWidget(self.closeButton, 0, 1, 1, 1)

        self.now = QLabel(ShutterPanel)
        self.now.setObjectName(u"now")
        self.now.setWordWrap(True)

        self.grid.addWidget(self.now, 1, 0, 1, 2)


        self.retranslateUi(ShutterPanel)

        QMetaObject.connectSlotsByName(ShutterPanel)
    # setupUi

    def retranslateUi(self, ShutterPanel):
        ShutterPanel.setTitle(QCoreApplication.translate("ShutterPanel", u"Uniblitz shutter", None))
        self.openButton.setText(QCoreApplication.translate("ShutterPanel", u"Open", None))
        self.closeButton.setText(QCoreApplication.translate("ShutterPanel", u"Close", None))
        self.now.setProperty(u"status", QCoreApplication.translate("ShutterPanel", u"muted", None))
    # retranslateUi

