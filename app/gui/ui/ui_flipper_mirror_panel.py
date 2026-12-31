# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'flipper_mirror_panel.ui'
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
    QPushButton, QSizePolicy, QWidget)

class Ui_FlipperMirrorPanel(object):
    def setupUi(self, FlipperMirrorPanel):
        if not FlipperMirrorPanel.objectName():
            FlipperMirrorPanel.setObjectName(u"FlipperMirrorPanel")
        self.row = QHBoxLayout(FlipperMirrorPanel)
        self.row.setObjectName(u"row")
        self.flipButton = QPushButton(FlipperMirrorPanel)
        self.flipButton.setObjectName(u"flipButton")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.flipButton.sizePolicy().hasHeightForWidth())
        self.flipButton.setSizePolicy(sizePolicy)
        self.flipButton.setMinimumSize(QSize(180, 0))
        self.flipButton.setIconSize(QSize(25, 25))

        self.row.addWidget(self.flipButton)

        self.now = QLabel(FlipperMirrorPanel)
        self.now.setObjectName(u"now")
        self.now.setWordWrap(True)

        self.row.addWidget(self.now)

        self.row.setStretch(1, 1)

        self.retranslateUi(FlipperMirrorPanel)

        QMetaObject.connectSlotsByName(FlipperMirrorPanel)
    # setupUi

    def retranslateUi(self, FlipperMirrorPanel):
        FlipperMirrorPanel.setTitle(QCoreApplication.translate("FlipperMirrorPanel", u"Flipper mirror", None))
#if QT_CONFIG(tooltip)
        self.flipButton.setToolTip(QCoreApplication.translate("FlipperMirrorPanel", u"The mirror's position: gray hexagon at 0, green at 1. Click to flip it to the other one.", None))
#endif // QT_CONFIG(tooltip)
        self.now.setProperty(u"status", QCoreApplication.translate("FlipperMirrorPanel", u"muted", None))
    # retranslateUi

