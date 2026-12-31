# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'flipper_page.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGroupBox, QHBoxLayout,
    QLabel, QPushButton, QScrollArea, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_FlipperPage(object):
    def setupUi(self, FlipperPage):
        if not FlipperPage.objectName():
            FlipperPage.setObjectName(u"FlipperPage")
        self.pageLayout = QVBoxLayout(FlipperPage)
        self.pageLayout.setObjectName(u"pageLayout")
        self.scanBox = QGroupBox(FlipperPage)
        self.scanBox.setObjectName(u"scanBox")
        self.scanLayout = QHBoxLayout(self.scanBox)
        self.scanLayout.setObjectName(u"scanLayout")
        self.scanButton = QPushButton(self.scanBox)
        self.scanButton.setObjectName(u"scanButton")

        self.scanLayout.addWidget(self.scanButton)

        self.status = QLabel(self.scanBox)
        self.status.setObjectName(u"status")
        self.status.setWordWrap(True)

        self.scanLayout.addWidget(self.status)

        self.scanLayout.setStretch(1, 1)

        self.pageLayout.addWidget(self.scanBox)

        self.mirrorsScroll = QScrollArea(FlipperPage)
        self.mirrorsScroll.setObjectName(u"mirrorsScroll")
        self.mirrorsScroll.setFrameShape(QFrame.Shape.NoFrame)
        self.mirrorsScroll.setWidgetResizable(True)
        self.mirrors = QWidget()
        self.mirrors.setObjectName(u"mirrors")
        self.mirrorsColumn = QVBoxLayout(self.mirrors)
        self.mirrorsColumn.setObjectName(u"mirrorsColumn")
        self.mirrorsColumn.setContentsMargins(0, 0, 0, 0)
        self.mirrorsLayout = QVBoxLayout()
        self.mirrorsLayout.setObjectName(u"mirrorsLayout")

        self.mirrorsColumn.addLayout(self.mirrorsLayout)

        self.mirrorsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.mirrorsColumn.addItem(self.mirrorsSpacer)

        self.mirrorsScroll.setWidget(self.mirrors)

        self.pageLayout.addWidget(self.mirrorsScroll)


        self.retranslateUi(FlipperPage)

        QMetaObject.connectSlotsByName(FlipperPage)
    # setupUi

    def retranslateUi(self, FlipperPage):
        self.scanBox.setTitle(QCoreApplication.translate("FlipperPage", u"Flipper mirrors", None))
#if QT_CONFIG(tooltip)
        self.scanButton.setToolTip(QCoreApplication.translate("FlipperPage", u"Look for every Thorlabs flipper mirror plugged into this PC and connect it. This does not move them.", None))
#endif // QT_CONFIG(tooltip)
        self.scanButton.setText(QCoreApplication.translate("FlipperPage", u"Scan for mirrors", None))
        self.status.setProperty(u"status", QCoreApplication.translate("FlipperPage", u"muted", None))
        pass
    # retranslateUi

