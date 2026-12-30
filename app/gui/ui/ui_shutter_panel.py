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
from PySide6.QtWidgets import (QApplication, QGroupBox, QLabel, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_ShutterPanel(object):
    def setupUi(self, ShutterPanel):
        if not ShutterPanel.objectName():
            ShutterPanel.setObjectName(u"ShutterPanel")
        self.column = QVBoxLayout(ShutterPanel)
        self.column.setObjectName(u"column")
        self.shutterButton = QPushButton(ShutterPanel)
        self.shutterButton.setObjectName(u"shutterButton")
        self.shutterButton.setIconSize(QSize(25, 25))

        self.column.addWidget(self.shutterButton, 0, Qt.AlignLeft)

        self.now = QLabel(ShutterPanel)
        self.now.setObjectName(u"now")
        self.now.setWordWrap(True)

        self.column.addWidget(self.now)


        self.retranslateUi(ShutterPanel)

        QMetaObject.connectSlotsByName(ShutterPanel)
    # setupUi

    def retranslateUi(self, ShutterPanel):
        ShutterPanel.setTitle(QCoreApplication.translate("ShutterPanel", u"Uniblitz shutter", None))
        self.shutterButton.setText(QCoreApplication.translate("ShutterPanel", u"Unknown", None))
        self.now.setProperty(u"status", QCoreApplication.translate("ShutterPanel", u"muted", None))
    # retranslateUi

