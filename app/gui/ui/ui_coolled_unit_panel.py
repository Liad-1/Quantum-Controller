# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coolled_unit_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QGroupBox,
    QLabel, QPushButton, QSizePolicy, QWidget)

class Ui_CoolLEDUnitPanel(object):
    def setupUi(self, CoolLEDUnitPanel):
        if not CoolLEDUnitPanel.objectName():
            CoolLEDUnitPanel.setObjectName(u"CoolLEDUnitPanel")
        self.grid = QGridLayout(CoolLEDUnitPanel)
        self.grid.setObjectName(u"grid")
        self.lockPod = QCheckBox(CoolLEDUnitPanel)
        self.lockPod.setObjectName(u"lockPod")

        self.grid.addWidget(self.lockPod, 0, 0, 1, 1)

        self.readButton = QPushButton(CoolLEDUnitPanel)
        self.readButton.setObjectName(u"readButton")

        self.grid.addWidget(self.readButton, 0, 1, 1, 1)

        self.info = QLabel(CoolLEDUnitPanel)
        self.info.setObjectName(u"info")
        self.info.setWordWrap(True)

        self.grid.addWidget(self.info, 1, 0, 1, 2)


        self.retranslateUi(CoolLEDUnitPanel)

        QMetaObject.connectSlotsByName(CoolLEDUnitPanel)
    # setupUi

    def retranslateUi(self, CoolLEDUnitPanel):
        CoolLEDUnitPanel.setTitle(QCoreApplication.translate("CoolLEDUnitPanel", u"Unit", None))
        self.lockPod.setText(QCoreApplication.translate("CoolLEDUnitPanel", u"Lock the Control Pod", None))
#if QT_CONFIG(tooltip)
        self.lockPod.setToolTip(QCoreApplication.translate("CoolLEDUnitPanel", u"Ticked: the Control Pod's buttons do nothing, so a stray press can't change the light during a scan.", None))
#endif // QT_CONFIG(tooltip)
        self.readButton.setText(QCoreApplication.translate("CoolLEDUnitPanel", u"Read state now", None))
#if QT_CONFIG(tooltip)
        self.readButton.setToolTip(QCoreApplication.translate("CoolLEDUnitPanel", u"Ask the unit for every channel's state (it is also read every 2 s).", None))
#endif // QT_CONFIG(tooltip)
        self.info.setProperty(u"status", QCoreApplication.translate("CoolLEDUnitPanel", u"muted", None))
    # retranslateUi

