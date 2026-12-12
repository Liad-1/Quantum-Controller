# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QSizePolicy,
    QSpacerItem, QTabWidget, QVBoxLayout, QWidget)

from app.gui.qtbase import PlotWidget

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1350, 750)
        MainWindow.setMinimumSize(QSize(1000, 600))
        self.central = QWidget(MainWindow)
        self.central.setObjectName(u"central")
        self.centralLayout = QVBoxLayout(self.central)
        self.centralLayout.setObjectName(u"centralLayout")
        self.centralLayout.setContentsMargins(0, 0, 0, 0)
        self.tabs = QTabWidget(self.central)
        self.tabs.setObjectName(u"tabs")
        self.signalTab = QWidget()
        self.signalTab.setObjectName(u"signalTab")
        self.signalTabLayout = QHBoxLayout(self.signalTab)
        self.signalTabLayout.setObjectName(u"signalTabLayout")
        self.controls = QWidget(self.signalTab)
        self.controls.setObjectName(u"controls")
        self.controls.setMaximumWidth(420)
        self.controlsLayout = QVBoxLayout(self.controls)
        self.controlsLayout.setObjectName(u"controlsLayout")
        self.controlsLayout.setContentsMargins(0, 0, 0, 0)
        self.scanInfo = QLabel(self.controls)
        self.scanInfo.setObjectName(u"scanInfo")

        self.controlsLayout.addWidget(self.scanInfo)

        self.scanBox = QGroupBox(self.controls)
        self.scanBox.setObjectName(u"scanBox")
        self.scanLayout = QHBoxLayout(self.scanBox)
        self.scanLayout.setObjectName(u"scanLayout")
        self.patternLayout = QHBoxLayout()
        self.patternLayout.setObjectName(u"patternLayout")

        self.scanLayout.addLayout(self.patternLayout)

        self.scanSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.scanLayout.addItem(self.scanSpacer)

        self.manual = QCheckBox(self.scanBox)
        self.manual.setObjectName(u"manual")

        self.scanLayout.addWidget(self.manual)


        self.controlsLayout.addWidget(self.scanBox)

        self.channelsLayout = QVBoxLayout()
        self.channelsLayout.setObjectName(u"channelsLayout")

        self.controlsLayout.addLayout(self.channelsLayout)

        self.testBox = QGroupBox(self.controls)
        self.testBox.setObjectName(u"testBox")
        self.testLayout = QVBoxLayout(self.testBox)
        self.testLayout.setObjectName(u"testLayout")
        self.testChoicesLayout = QVBoxLayout()
        self.testChoicesLayout.setObjectName(u"testChoicesLayout")

        self.testLayout.addLayout(self.testChoicesLayout)

        self.windowRow = QHBoxLayout()
        self.windowRow.setObjectName(u"windowRow")
        self.windowLabel = QLabel(self.testBox)
        self.windowLabel.setObjectName(u"windowLabel")

        self.windowRow.addWidget(self.windowLabel)

        self.tWindow = QLineEdit(self.testBox)
        self.tWindow.setObjectName(u"tWindow")
        self.tWindow.setMaximumWidth(80)

        self.windowRow.addWidget(self.tWindow)

        self.windowUnit = QLabel(self.testBox)
        self.windowUnit.setObjectName(u"windowUnit")

        self.windowRow.addWidget(self.windowUnit)

        self.windowSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.windowRow.addItem(self.windowSpacer)


        self.testLayout.addLayout(self.windowRow)


        self.controlsLayout.addWidget(self.testBox)

        self.enterHint = QLabel(self.controls)
        self.enterHint.setObjectName(u"enterHint")

        self.controlsLayout.addWidget(self.enterHint)

        self.status = QLabel(self.controls)
        self.status.setObjectName(u"status")
        self.status.setWordWrap(True)

        self.controlsLayout.addWidget(self.status)

        self.controlsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.controlsLayout.addItem(self.controlsSpacer)


        self.signalTabLayout.addWidget(self.controls)

        self.plot = PlotWidget(self.signalTab)
        self.plot.setObjectName(u"plot")

        self.signalTabLayout.addWidget(self.plot)

        self.signalTabLayout.setStretch(1, 1)
        self.tabs.addTab(self.signalTab, "")

        self.centralLayout.addWidget(self.tabs)

        MainWindow.setCentralWidget(self.central)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Quantum Controller", None))
        self.scanInfo.setProperty(u"status", QCoreApplication.translate("MainWindow", u"muted", None))
        self.scanInfo.setText(QCoreApplication.translate("MainWindow", u"Scan:", None))
        self.scanBox.setTitle(QCoreApplication.translate("MainWindow", u"Scan pattern", None))
        self.manual.setText(QCoreApplication.translate("MainWindow", u"Manual (per channel)", None))
        self.testBox.setTitle(QCoreApplication.translate("MainWindow", u"Test", None))
        self.windowLabel.setText(QCoreApplication.translate("MainWindow", u"Time window", None))
        self.windowUnit.setText(QCoreApplication.translate("MainWindow", u"s  (empty = all)", None))
        self.enterHint.setProperty(u"status", QCoreApplication.translate("MainWindow", u"muted", None))
        self.enterHint.setText(QCoreApplication.translate("MainWindow", u"Typed values apply when you press Enter.", None))
        self.status.setProperty(u"status", QCoreApplication.translate("MainWindow", u"muted", None))
        self.tabs.setTabText(self.tabs.indexOf(self.signalTab), QCoreApplication.translate("MainWindow", u"Signal Configuration", None))
    # retranslateUi

