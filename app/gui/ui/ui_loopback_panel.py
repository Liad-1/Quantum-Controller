# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'loopback_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_LoopbackPanel(object):
    def setupUi(self, LoopbackPanel):
        if not LoopbackPanel.objectName():
            LoopbackPanel.setObjectName(u"LoopbackPanel")
        self.panelLayout = QVBoxLayout(LoopbackPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.help = QLabel(LoopbackPanel)
        self.help.setObjectName(u"help")
        self.help.setWordWrap(True)

        self.panelLayout.addWidget(self.help)

        self.runButton = QPushButton(LoopbackPanel)
        self.runButton.setObjectName(u"runButton")

        self.panelLayout.addWidget(self.runButton)

        self.viewRow = QHBoxLayout()
        self.viewRow.setObjectName(u"viewRow")
        self.viewLabel = QLabel(LoopbackPanel)
        self.viewLabel.setObjectName(u"viewLabel")

        self.viewRow.addWidget(self.viewLabel)

        self.viewChoicesLayout = QHBoxLayout()
        self.viewChoicesLayout.setObjectName(u"viewChoicesLayout")

        self.viewRow.addLayout(self.viewChoicesLayout)

        self.viewSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.viewRow.addItem(self.viewSpacer)


        self.panelLayout.addLayout(self.viewRow)

        self.results = QLabel(LoopbackPanel)
        self.results.setObjectName(u"results")
        font = QFont()
        font.setFamilies([u"Consolas"])
        font.setPointSize(9)
        self.results.setFont(font)

        self.panelLayout.addWidget(self.results)


        self.retranslateUi(LoopbackPanel)

        QMetaObject.connectSlotsByName(LoopbackPanel)
    # setupUi

    def retranslateUi(self, LoopbackPanel):
        LoopbackPanel.setTitle(QCoreApplication.translate("LoopbackPanel", u"Send && receive", None))
        self.help.setProperty(u"status", QCoreApplication.translate("LoopbackPanel", u"muted", None))
        self.help.setText(QCoreApplication.translate("LoopbackPanel", u"Sends the signal from Signal Configuration once on ao0/ao1 and records ai0/ai1.\n"
"Wiring: AO0\u2192AI0+, AO1\u2192AI1+, AGND\u2192AI0\u2212 and AI1\u2212.", None))
        self.runButton.setText(QCoreApplication.translate("LoopbackPanel", u"Run", None))
        self.viewLabel.setText(QCoreApplication.translate("LoopbackPanel", u"View:", None))
        self.results.setProperty(u"status", QCoreApplication.translate("LoopbackPanel", u"muted", None))
    # retranslateUi

