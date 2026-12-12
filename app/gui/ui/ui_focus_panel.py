# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'focus_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QGroupBox, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QWidget)

class Ui_FocusPanel(object):
    def setupUi(self, FocusPanel):
        if not FocusPanel.objectName():
            FocusPanel.setObjectName(u"FocusPanel")
        self.grid = QGridLayout(FocusPanel)
        self.grid.setObjectName(u"grid")
        self.targetLabel = QLabel(FocusPanel)
        self.targetLabel.setObjectName(u"targetLabel")

        self.grid.addWidget(self.targetLabel, 0, 0, 1, 1)

        self.target = QLineEdit(FocusPanel)
        self.target.setObjectName(u"target")
        self.target.setMaximumWidth(90)

        self.grid.addWidget(self.target, 0, 1, 1, 1)

        self.targetUnit = QLabel(FocusPanel)
        self.targetUnit.setObjectName(u"targetUnit")

        self.grid.addWidget(self.targetUnit, 0, 2, 1, 1)

        self.moveButton = QPushButton(FocusPanel)
        self.moveButton.setObjectName(u"moveButton")

        self.grid.addWidget(self.moveButton, 0, 3, 1, 1)

        self.jogLabel = QLabel(FocusPanel)
        self.jogLabel.setObjectName(u"jogLabel")

        self.grid.addWidget(self.jogLabel, 1, 0, 1, 1)

        self.jog = QLineEdit(FocusPanel)
        self.jog.setObjectName(u"jog")
        self.jog.setMaximumWidth(90)

        self.grid.addWidget(self.jog, 1, 1, 1, 1)

        self.jogUnit = QLabel(FocusPanel)
        self.jogUnit.setObjectName(u"jogUnit")

        self.grid.addWidget(self.jogUnit, 1, 2, 1, 1)

        self.jogButtons = QHBoxLayout()
        self.jogButtons.setObjectName(u"jogButtons")
        self.jogMinus = QPushButton(FocusPanel)
        self.jogMinus.setObjectName(u"jogMinus")
        self.jogMinus.setMaximumWidth(32)

        self.jogButtons.addWidget(self.jogMinus)

        self.jogPlus = QPushButton(FocusPanel)
        self.jogPlus.setObjectName(u"jogPlus")
        self.jogPlus.setMaximumWidth(32)

        self.jogButtons.addWidget(self.jogPlus)


        self.grid.addLayout(self.jogButtons, 1, 3, 1, 1)

        self.stepLabel = QLabel(FocusPanel)
        self.stepLabel.setObjectName(u"stepLabel")

        self.grid.addWidget(self.stepLabel, 2, 0, 1, 1)

        self.step = QComboBox(FocusPanel)
        self.step.setObjectName(u"step")

        self.grid.addWidget(self.step, 2, 1, 1, 1)

        self.stepUnit = QLabel(FocusPanel)
        self.stepUnit.setObjectName(u"stepUnit")

        self.grid.addWidget(self.stepUnit, 2, 2, 1, 1)

        self.stepSet = QPushButton(FocusPanel)
        self.stepSet.setObjectName(u"stepSet")

        self.grid.addWidget(self.stepSet, 2, 3, 1, 1)

        self.focusNow = QLabel(FocusPanel)
        self.focusNow.setObjectName(u"focusNow")
        self.focusNow.setWordWrap(True)

        self.grid.addWidget(self.focusNow, 3, 0, 1, 4)

        self.line1 = QFrame(FocusPanel)
        self.line1.setObjectName(u"line1")
        self.line1.setFrameShape(QFrame.Shape.HLine)
        self.line1.setFrameShadow(QFrame.Shadow.Sunken)

        self.grid.addWidget(self.line1, 4, 0, 1, 4)

        self.offsetLabel = QLabel(FocusPanel)
        self.offsetLabel.setObjectName(u"offsetLabel")

        self.grid.addWidget(self.offsetLabel, 5, 0, 1, 1)

        self.offset = QLineEdit(FocusPanel)
        self.offset.setObjectName(u"offset")
        self.offset.setMaximumWidth(90)

        self.grid.addWidget(self.offset, 5, 1, 1, 1)

        self.offsetMove = QPushButton(FocusPanel)
        self.offsetMove.setObjectName(u"offsetMove")

        self.grid.addWidget(self.offsetMove, 5, 3, 1, 1)

        self.offsetNow = QLabel(FocusPanel)
        self.offsetNow.setObjectName(u"offsetNow")
        self.offsetNow.setWordWrap(True)

        self.grid.addWidget(self.offsetNow, 6, 0, 1, 4)

        self.line2 = QFrame(FocusPanel)
        self.line2.setObjectName(u"line2")
        self.line2.setFrameShape(QFrame.Shape.HLine)
        self.line2.setFrameShadow(QFrame.Shadow.Sunken)

        self.grid.addWidget(self.line2, 7, 0, 1, 4)

        self.pfsLabel = QLabel(FocusPanel)
        self.pfsLabel.setObjectName(u"pfsLabel")

        self.grid.addWidget(self.pfsLabel, 8, 0, 1, 1)

        self.pfsButtons = QHBoxLayout()
        self.pfsButtons.setObjectName(u"pfsButtons")
        self.pfsOn = QPushButton(FocusPanel)
        self.pfsOn.setObjectName(u"pfsOn")

        self.pfsButtons.addWidget(self.pfsOn)

        self.pfsOff = QPushButton(FocusPanel)
        self.pfsOff.setObjectName(u"pfsOff")

        self.pfsButtons.addWidget(self.pfsOff)

        self.pfsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pfsButtons.addItem(self.pfsSpacer)


        self.grid.addLayout(self.pfsButtons, 8, 1, 1, 3)

        self.pfsNow = QLabel(FocusPanel)
        self.pfsNow.setObjectName(u"pfsNow")
        self.pfsNow.setWordWrap(True)

        self.grid.addWidget(self.pfsNow, 9, 0, 1, 4)


        self.retranslateUi(FocusPanel)

        QMetaObject.connectSlotsByName(FocusPanel)
    # setupUi

    def retranslateUi(self, FocusPanel):
        FocusPanel.setTitle(QCoreApplication.translate("FocusPanel", u"Focus", None))
        self.targetLabel.setText(QCoreApplication.translate("FocusPanel", u"Go to", None))
        self.targetUnit.setText(QCoreApplication.translate("FocusPanel", u"\u00b5m", None))
        self.moveButton.setText(QCoreApplication.translate("FocusPanel", u"Move", None))
        self.jogLabel.setText(QCoreApplication.translate("FocusPanel", u"Jog", None))
        self.jog.setText(QCoreApplication.translate("FocusPanel", u"1", None))
        self.jogUnit.setText(QCoreApplication.translate("FocusPanel", u"\u00b5m", None))
        self.jogMinus.setText(QCoreApplication.translate("FocusPanel", u"\u2212", None))
        self.jogPlus.setText(QCoreApplication.translate("FocusPanel", u"+", None))
        self.stepLabel.setText(QCoreApplication.translate("FocusPanel", u"Step size", None))
        self.stepUnit.setText(QCoreApplication.translate("FocusPanel", u"nm", None))
        self.stepSet.setText(QCoreApplication.translate("FocusPanel", u"Set", None))
        self.focusNow.setProperty(u"status", QCoreApplication.translate("FocusPanel", u"muted", None))
        self.offsetLabel.setText(QCoreApplication.translate("FocusPanel", u"PFS offset", None))
        self.offsetMove.setText(QCoreApplication.translate("FocusPanel", u"Move", None))
        self.offsetNow.setProperty(u"status", QCoreApplication.translate("FocusPanel", u"muted", None))
        self.pfsLabel.setText(QCoreApplication.translate("FocusPanel", u"Perfect Focus", None))
        self.pfsOn.setText(QCoreApplication.translate("FocusPanel", u"On", None))
        self.pfsOff.setText(QCoreApplication.translate("FocusPanel", u"Off", None))
        self.pfsNow.setProperty(u"status", QCoreApplication.translate("FocusPanel", u"muted", None))
    # retranslateUi

