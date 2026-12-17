# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'selector_tab.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QSizePolicy, QSpacerItem, QStackedWidget, QVBoxLayout,
    QWidget)

class Ui_SelectorTab(object):
    def setupUi(self, SelectorTab):
        if not SelectorTab.objectName():
            SelectorTab.setObjectName(u"SelectorTab")
        self.tabLayout = QVBoxLayout(SelectorTab)
        self.tabLayout.setObjectName(u"tabLayout")
        self.selectorRow = QHBoxLayout()
        self.selectorRow.setObjectName(u"selectorRow")
        self.selectorRow.setContentsMargins(9, -1, -1, -1)
        self.label = QLabel(SelectorTab)
        self.label.setObjectName(u"label")

        self.selectorRow.addWidget(self.label)

        self.selector = QComboBox(SelectorTab)
        self.selector.setObjectName(u"selector")
        self.selector.setMinimumSize(QSize(200, 0))

        self.selectorRow.addWidget(self.selector)

        self.status = QLabel(SelectorTab)
        self.status.setObjectName(u"status")

        self.selectorRow.addWidget(self.status)

        self.selectorSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.selectorRow.addItem(self.selectorSpacer)


        self.tabLayout.addLayout(self.selectorRow)

        self.pages = QStackedWidget(SelectorTab)
        self.pages.setObjectName(u"pages")

        self.tabLayout.addWidget(self.pages)

        self.tabLayout.setStretch(1, 1)

        self.retranslateUi(SelectorTab)

        QMetaObject.connectSlotsByName(SelectorTab)
    # setupUi

    def retranslateUi(self, SelectorTab):
        self.status.setProperty(u"status", QCoreApplication.translate("SelectorTab", u"muted", None))
        pass
    # retranslateUi

