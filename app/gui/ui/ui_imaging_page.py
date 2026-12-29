# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'imaging_page.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QScrollArea, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from app.gui.qtbase import PlotWidget

class Ui_ImagingPage(object):
    def setupUi(self, ImagingPage):
        if not ImagingPage.objectName():
            ImagingPage.setObjectName(u"ImagingPage")
        self.pageLayout = QHBoxLayout(ImagingPage)
        self.pageLayout.setObjectName(u"pageLayout")
        self.controlsScroll = QScrollArea(ImagingPage)
        self.controlsScroll.setObjectName(u"controlsScroll")
        self.controlsScroll.setMinimumWidth(436)
        self.controlsScroll.setMaximumWidth(436)
        self.controlsScroll.setFrameShape(QFrame.Shape.NoFrame)
        self.controlsScroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.controlsScroll.setWidgetResizable(True)
        self.controls = QWidget()
        self.controls.setObjectName(u"controls")
        self.controlsLayout = QVBoxLayout(self.controls)
        self.controlsLayout.setObjectName(u"controlsLayout")
        self.controlsLayout.setContentsMargins(0, 0, 0, 0)
        self.deviceStatus = QLabel(self.controls)
        self.deviceStatus.setObjectName(u"deviceStatus")
        self.deviceStatus.setWordWrap(True)

        self.controlsLayout.addWidget(self.deviceStatus)

        self.panelsLayout = QVBoxLayout()
        self.panelsLayout.setObjectName(u"panelsLayout")

        self.controlsLayout.addLayout(self.panelsLayout)

        self.controlsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.controlsLayout.addItem(self.controlsSpacer)

        self.controlsScroll.setWidget(self.controls)

        self.pageLayout.addWidget(self.controlsScroll)

        self.plot = PlotWidget(ImagingPage)
        self.plot.setObjectName(u"plot")

        self.pageLayout.addWidget(self.plot)

        self.pageLayout.setStretch(1, 1)

        self.retranslateUi(ImagingPage)

        QMetaObject.connectSlotsByName(ImagingPage)
    # setupUi

    def retranslateUi(self, ImagingPage):
        self.deviceStatus.setProperty(u"status", QCoreApplication.translate("ImagingPage", u"muted", None))
        pass
    # retranslateUi

