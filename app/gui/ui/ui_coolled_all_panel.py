# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coolled_all_panel.ui'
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

class Ui_CoolLEDAllPanel(object):
    def setupUi(self, CoolLEDAllPanel):
        if not CoolLEDAllPanel.objectName():
            CoolLEDAllPanel.setObjectName(u"CoolLEDAllPanel")
        self.grid = QGridLayout(CoolLEDAllPanel)
        self.grid.setObjectName(u"grid")
        self.allOnButton = QPushButton(CoolLEDAllPanel)
        self.allOnButton.setObjectName(u"allOnButton")

        self.grid.addWidget(self.allOnButton, 0, 0, 1, 1)

        self.allOffButton = QPushButton(CoolLEDAllPanel)
        self.allOffButton.setObjectName(u"allOffButton")

        self.grid.addWidget(self.allOffButton, 0, 1, 1, 1)

        self.dimmerButton = QPushButton(CoolLEDAllPanel)
        self.dimmerButton.setObjectName(u"dimmerButton")

        self.grid.addWidget(self.dimmerButton, 1, 0, 1, 1)

        self.brighterButton = QPushButton(CoolLEDAllPanel)
        self.brighterButton.setObjectName(u"brighterButton")

        self.grid.addWidget(self.brighterButton, 1, 1, 1, 1)

        self.note = QLabel(CoolLEDAllPanel)
        self.note.setObjectName(u"note")
        self.note.setWordWrap(True)

        self.grid.addWidget(self.note, 2, 0, 1, 2)


        self.retranslateUi(CoolLEDAllPanel)

        QMetaObject.connectSlotsByName(CoolLEDAllPanel)
    # setupUi

    def retranslateUi(self, CoolLEDAllPanel):
        CoolLEDAllPanel.setTitle(QCoreApplication.translate("CoolLEDAllPanel", u"All LED channels", None))
        self.allOnButton.setText(QCoreApplication.translate("CoolLEDAllPanel", u"Turn on all selected", None))
#if QT_CONFIG(tooltip)
        self.allOnButton.setToolTip(QCoreApplication.translate("CoolLEDAllPanel", u"Light every channel ticked \"Switched by the all selected buttons\", like the Control Pod's on/off button.", None))
#endif // QT_CONFIG(tooltip)
        self.allOffButton.setText(QCoreApplication.translate("CoolLEDAllPanel", u"Turn off all selected", None))
        self.dimmerButton.setText(QCoreApplication.translate("CoolLEDAllPanel", u"Dimmer (all -1%)", None))
#if QT_CONFIG(tooltip)
        self.dimmerButton.setToolTip(QCoreApplication.translate("CoolLEDAllPanel", u"Lower every channel's intensity, keeping the ratio between them.", None))
#endif // QT_CONFIG(tooltip)
        self.brighterButton.setText(QCoreApplication.translate("CoolLEDAllPanel", u"Brighter (all +1%)", None))
#if QT_CONFIG(tooltip)
        self.brighterButton.setToolTip(QCoreApplication.translate("CoolLEDAllPanel", u"Raise every channel's intensity, keeping the ratio between them.", None))
#endif // QT_CONFIG(tooltip)
        self.note.setProperty(u"status", QCoreApplication.translate("CoolLEDAllPanel", u"muted", None))
        self.note.setText(QCoreApplication.translate("CoolLEDAllPanel", u"Brighter / Dimmer move the brightest channel by 1% and the others in proportion.", None))
    # retranslateUi

