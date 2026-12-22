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
from PySide6.QtWidgets import (QApplication, QGroupBox, QLabel, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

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

        self.channels = QLabel(LoopbackPanel)
        self.channels.setObjectName(u"channels")
        self.channels.setWordWrap(True)

        self.panelLayout.addWidget(self.channels)

        self.inputStatus = QLabel(LoopbackPanel)
        self.inputStatus.setObjectName(u"inputStatus")

        self.panelLayout.addWidget(self.inputStatus)

        self.runButton = QPushButton(LoopbackPanel)
        self.runButton.setObjectName(u"runButton")

        self.panelLayout.addWidget(self.runButton)

        self.stopButton = QPushButton(LoopbackPanel)
        self.stopButton.setObjectName(u"stopButton")
        self.stopButton.setEnabled(False)

        self.panelLayout.addWidget(self.stopButton)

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
        self.help.setText(QCoreApplication.translate("LoopbackPanel", u"Sends the scan signal once on X and Y and records it back.", None))
        self.inputStatus.setProperty(u"status", QCoreApplication.translate("LoopbackPanel", u"muted", None))
        self.runButton.setText(QCoreApplication.translate("LoopbackPanel", u"Run", None))
#if QT_CONFIG(tooltip)
        self.stopButton.setToolTip(QCoreApplication.translate("LoopbackPanel", u"End the signal now and set both outputs to 0 V", None))
#endif // QT_CONFIG(tooltip)
        self.stopButton.setText(QCoreApplication.translate("LoopbackPanel", u"Stop", None))
        self.results.setProperty(u"status", QCoreApplication.translate("LoopbackPanel", u"muted", None))
    # retranslateUi

