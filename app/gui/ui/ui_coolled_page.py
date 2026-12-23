# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coolled_page.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_CoolLEDPage(object):
    def setupUi(self, CoolLEDPage):
        if not CoolLEDPage.objectName():
            CoolLEDPage.setObjectName(u"CoolLEDPage")
        self.pageLayout = QHBoxLayout(CoolLEDPage)
        self.pageLayout.setObjectName(u"pageLayout")
        self.left = QWidget(CoolLEDPage)
        self.left.setObjectName(u"left")
        self.left.setMaximumWidth(420)
        self.leftColumn = QVBoxLayout(self.left)
        self.leftColumn.setObjectName(u"leftColumn")
        self.leftColumn.setContentsMargins(0, 0, 0, 0)
        self.leftLayout = QVBoxLayout()
        self.leftLayout.setObjectName(u"leftLayout")

        self.leftColumn.addLayout(self.leftLayout)

        self.leftSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.leftColumn.addItem(self.leftSpacer)


        self.pageLayout.addWidget(self.left)

        self.rightColumn = QVBoxLayout()
        self.rightColumn.setObjectName(u"rightColumn")
        self.channelsGrid = QGridLayout()
        self.channelsGrid.setObjectName(u"channelsGrid")

        self.rightColumn.addLayout(self.channelsGrid)

        self.rightSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.rightColumn.addItem(self.rightSpacer)


        self.pageLayout.addLayout(self.rightColumn)

        self.pageLayout.setStretch(1, 1)

        self.retranslateUi(CoolLEDPage)

        QMetaObject.connectSlotsByName(CoolLEDPage)
    # setupUi

    def retranslateUi(self, CoolLEDPage):
        pass
    # retranslateUi

