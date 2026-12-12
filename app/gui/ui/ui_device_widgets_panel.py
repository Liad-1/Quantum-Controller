# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'device_widgets_panel.ui'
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
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_DeviceWidgetsPanel(object):
    def setupUi(self, DeviceWidgetsPanel):
        if not DeviceWidgetsPanel.objectName():
            DeviceWidgetsPanel.setObjectName(u"DeviceWidgetsPanel")
        self.panelLayout = QVBoxLayout(DeviceWidgetsPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.rows = QGridLayout()
        self.rows.setObjectName(u"rows")

        self.panelLayout.addLayout(self.rows)

        self.note = QLabel(DeviceWidgetsPanel)
        self.note.setObjectName(u"note")
        self.note.setWordWrap(True)

        self.panelLayout.addWidget(self.note)


        self.retranslateUi(DeviceWidgetsPanel)

        QMetaObject.connectSlotsByName(DeviceWidgetsPanel)
    # setupUi

    def retranslateUi(self, DeviceWidgetsPanel):
        DeviceWidgetsPanel.setTitle(QCoreApplication.translate("DeviceWidgetsPanel", u"Devices", None))
        self.note.setProperty(u"status", QCoreApplication.translate("DeviceWidgetsPanel", u"muted", None))
    # retranslateUi

