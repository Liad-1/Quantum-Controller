# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'microscope_tab.ui'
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

class Ui_MicroscopeTab(object):
    def setupUi(self, MicroscopeTab):
        if not MicroscopeTab.objectName():
            MicroscopeTab.setObjectName(u"MicroscopeTab")
        self.tabLayout = QHBoxLayout(MicroscopeTab)
        self.tabLayout.setObjectName(u"tabLayout")
        self.leftLayout = QVBoxLayout()
        self.leftLayout.setObjectName(u"leftLayout")
        self.leftSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.leftLayout.addItem(self.leftSpacer)


        self.tabLayout.addLayout(self.leftLayout)

        self.rightLayout = QVBoxLayout()
        self.rightLayout.setObjectName(u"rightLayout")
        self.rightSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.rightLayout.addItem(self.rightSpacer)


        self.tabLayout.addLayout(self.rightLayout)

        self.readLayout = QVBoxLayout()
        self.readLayout.setObjectName(u"readLayout")

        self.tabLayout.addLayout(self.readLayout)

        self.tabLayout.setStretch(2, 1)

        self.retranslateUi(MicroscopeTab)

        QMetaObject.connectSlotsByName(MicroscopeTab)
    # setupUi

    def retranslateUi(self, MicroscopeTab):
        pass
    # retranslateUi

