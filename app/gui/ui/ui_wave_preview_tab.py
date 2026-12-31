# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'wave_preview_tab.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QListWidget,
    QListWidgetItem, QSizePolicy, QVBoxLayout, QWidget)

from app.gui.qtbase import PlotWidget

class Ui_WavePreviewTab(object):
    def setupUi(self, WavePreviewTab):
        if not WavePreviewTab.objectName():
            WavePreviewTab.setObjectName(u"WavePreviewTab")
        self.wavePreviewLayout = QHBoxLayout(WavePreviewTab)
        self.wavePreviewLayout.setObjectName(u"wavePreviewLayout")
        self.controls = QWidget(WavePreviewTab)
        self.controls.setObjectName(u"controls")
        self.controls.setMaximumWidth(260)
        self.controlsLayout = QVBoxLayout(self.controls)
        self.controlsLayout.setObjectName(u"controlsLayout")
        self.controlsLayout.setContentsMargins(0, 0, 0, 0)
        self.waves = QListWidget(self.controls)
        self.waves.setObjectName(u"waves")

        self.controlsLayout.addWidget(self.waves)

        self.status = QLabel(self.controls)
        self.status.setObjectName(u"status")
        self.status.setWordWrap(True)

        self.controlsLayout.addWidget(self.status)


        self.wavePreviewLayout.addWidget(self.controls)

        self.plot = PlotWidget(WavePreviewTab)
        self.plot.setObjectName(u"plot")

        self.wavePreviewLayout.addWidget(self.plot)

        self.wavePreviewLayout.setStretch(1, 1)

        self.retranslateUi(WavePreviewTab)

        QMetaObject.connectSlotsByName(WavePreviewTab)
    # setupUi

    def retranslateUi(self, WavePreviewTab):
        self.status.setProperty(u"status", QCoreApplication.translate("WavePreviewTab", u"muted", None))
        pass
    # retranslateUi

