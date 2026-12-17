# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'timetagger_page.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

from app.gui.qtbase import PlotWidget

class Ui_TimeTaggerPage(object):
    def setupUi(self, TimeTaggerPage):
        if not TimeTaggerPage.objectName():
            TimeTaggerPage.setObjectName(u"TimeTaggerPage")
        self.pageLayout = QHBoxLayout(TimeTaggerPage)
        self.pageLayout.setObjectName(u"pageLayout")
        self.controls = QWidget(TimeTaggerPage)
        self.controls.setObjectName(u"controls")
        self.controls.setMaximumWidth(420)
        self.controlsLayout = QVBoxLayout(self.controls)
        self.controlsLayout.setObjectName(u"controlsLayout")
        self.controlsLayout.setContentsMargins(0, 0, 0, 0)
        self.panelsLayout = QVBoxLayout()
        self.panelsLayout.setObjectName(u"panelsLayout")

        self.controlsLayout.addLayout(self.panelsLayout)

        self.controlsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.controlsLayout.addItem(self.controlsSpacer)


        self.pageLayout.addWidget(self.controls)

        self.plot = PlotWidget(TimeTaggerPage)
        self.plot.setObjectName(u"plot")

        self.pageLayout.addWidget(self.plot)

        self.pageLayout.setStretch(1, 1)

        self.retranslateUi(TimeTaggerPage)

        QMetaObject.connectSlotsByName(TimeTaggerPage)
    # setupUi

    def retranslateUi(self, TimeTaggerPage):
        pass
    # retranslateUi

