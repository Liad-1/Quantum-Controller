# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dc_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_DcPanel(object):
    def setupUi(self, DcPanel):
        if not DcPanel.objectName():
            DcPanel.setObjectName(u"DcPanel")
        self.panelLayout = QVBoxLayout(DcPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.inputs = QWidget(DcPanel)
        self.inputs.setObjectName(u"inputs")
        self.inputsLayout = QVBoxLayout(self.inputs)
        self.inputsLayout.setObjectName(u"inputsLayout")
        self.inputsLayout.setContentsMargins(0, 0, 0, 0)
        self.stepGrid = QGridLayout()
        self.stepGrid.setObjectName(u"stepGrid")
        self.ao0Label = QLabel(self.inputs)
        self.ao0Label.setObjectName(u"ao0Label")

        self.stepGrid.addWidget(self.ao0Label, 0, 0, 1, 1)

        self.ao0Minus = QPushButton(self.inputs)
        self.ao0Minus.setObjectName(u"ao0Minus")
        self.ao0Minus.setMaximumWidth(32)

        self.stepGrid.addWidget(self.ao0Minus, 0, 1, 1, 1)

        self.ao0Value = QLabel(self.inputs)
        self.ao0Value.setObjectName(u"ao0Value")
        self.ao0Value.setMinimumWidth(170)
        self.ao0Value.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.stepGrid.addWidget(self.ao0Value, 0, 2, 1, 1)

        self.ao0Plus = QPushButton(self.inputs)
        self.ao0Plus.setObjectName(u"ao0Plus")
        self.ao0Plus.setMaximumWidth(32)

        self.stepGrid.addWidget(self.ao0Plus, 0, 3, 1, 1)

        self.ao1Label = QLabel(self.inputs)
        self.ao1Label.setObjectName(u"ao1Label")

        self.stepGrid.addWidget(self.ao1Label, 1, 0, 1, 1)

        self.ao1Minus = QPushButton(self.inputs)
        self.ao1Minus.setObjectName(u"ao1Minus")
        self.ao1Minus.setMaximumWidth(32)

        self.stepGrid.addWidget(self.ao1Minus, 1, 1, 1, 1)

        self.ao1Value = QLabel(self.inputs)
        self.ao1Value.setObjectName(u"ao1Value")
        self.ao1Value.setMinimumWidth(170)
        self.ao1Value.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.stepGrid.addWidget(self.ao1Value, 1, 2, 1, 1)

        self.ao1Plus = QPushButton(self.inputs)
        self.ao1Plus.setObjectName(u"ao1Plus")
        self.ao1Plus.setMaximumWidth(32)

        self.stepGrid.addWidget(self.ao1Plus, 1, 3, 1, 1)


        self.inputsLayout.addLayout(self.stepGrid)

        self.goRow = QHBoxLayout()
        self.goRow.setObjectName(u"goRow")
        self.goLabel = QLabel(self.inputs)
        self.goLabel.setObjectName(u"goLabel")

        self.goRow.addWidget(self.goLabel)

        self.goX = QLineEdit(self.inputs)
        self.goX.setObjectName(u"goX")
        self.goX.setMaximumWidth(60)

        self.goRow.addWidget(self.goX)

        self.goXUnit = QLabel(self.inputs)
        self.goXUnit.setObjectName(u"goXUnit")

        self.goRow.addWidget(self.goXUnit)

        self.goY = QLineEdit(self.inputs)
        self.goY.setObjectName(u"goY")
        self.goY.setMaximumWidth(60)

        self.goRow.addWidget(self.goY)

        self.goYUnit = QLabel(self.inputs)
        self.goYUnit.setObjectName(u"goYUnit")

        self.goRow.addWidget(self.goYUnit)

        self.goButton = QPushButton(self.inputs)
        self.goButton.setObjectName(u"goButton")
        self.goButton.setMaximumWidth(40)

        self.goRow.addWidget(self.goButton)

        self.goSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.goRow.addItem(self.goSpacer)


        self.inputsLayout.addLayout(self.goRow)

        self.zeroRow = QHBoxLayout()
        self.zeroRow.setObjectName(u"zeroRow")
        self.zeroButton = QPushButton(self.inputs)
        self.zeroButton.setObjectName(u"zeroButton")

        self.zeroRow.addWidget(self.zeroButton)

        self.zeroSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.zeroRow.addItem(self.zeroSpacer)


        self.inputsLayout.addLayout(self.zeroRow)


        self.panelLayout.addWidget(self.inputs)

        self.errorLabel = QLabel(DcPanel)
        self.errorLabel.setObjectName(u"errorLabel")
        self.errorLabel.setWordWrap(True)

        self.panelLayout.addWidget(self.errorLabel)

        self.outputStatus = QLabel(DcPanel)
        self.outputStatus.setObjectName(u"outputStatus")

        self.panelLayout.addWidget(self.outputStatus)

        self.help = QLabel(DcPanel)
        self.help.setObjectName(u"help")
        self.help.setWordWrap(True)

        self.panelLayout.addWidget(self.help)


        self.retranslateUi(DcPanel)

        QMetaObject.connectSlotsByName(DcPanel)
    # setupUi

    def retranslateUi(self, DcPanel):
        DcPanel.setTitle(QCoreApplication.translate("DcPanel", u"Manual DC output", None))
        self.ao0Label.setText(QCoreApplication.translate("DcPanel", u"ao0 (X)", None))
        self.ao0Minus.setText(QCoreApplication.translate("DcPanel", u"\u2212", None))
        self.ao0Plus.setText(QCoreApplication.translate("DcPanel", u"+", None))
        self.ao1Label.setText(QCoreApplication.translate("DcPanel", u"ao1 (Y)", None))
        self.ao1Minus.setText(QCoreApplication.translate("DcPanel", u"\u2212", None))
        self.ao1Plus.setText(QCoreApplication.translate("DcPanel", u"+", None))
        self.goLabel.setText(QCoreApplication.translate("DcPanel", u"Go to   X", None))
        self.goXUnit.setText(QCoreApplication.translate("DcPanel", u"\u00b5m   Y", None))
        self.goYUnit.setText(QCoreApplication.translate("DcPanel", u"\u00b5m", None))
        self.goButton.setText(QCoreApplication.translate("DcPanel", u"Go", None))
        self.zeroButton.setText(QCoreApplication.translate("DcPanel", u"Zero outputs", None))
        self.errorLabel.setProperty(u"status", QCoreApplication.translate("DcPanel", u"warn", None))
        self.outputStatus.setProperty(u"status", QCoreApplication.translate("DcPanel", u"muted", None))
        self.help.setProperty(u"status", QCoreApplication.translate("DcPanel", u"muted", None))
    # retranslateUi

