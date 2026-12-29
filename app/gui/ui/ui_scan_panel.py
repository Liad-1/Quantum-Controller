# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'scan_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QGroupBox,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_ScanPanel(object):
    def setupUi(self, ScanPanel):
        if not ScanPanel.objectName():
            ScanPanel.setObjectName(u"ScanPanel")
        self.panelLayout = QVBoxLayout(ScanPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.scanGrid = QGridLayout()
        self.scanGrid.setObjectName(u"scanGrid")
        self.sizeLabel = QLabel(ScanPanel)
        self.sizeLabel.setObjectName(u"sizeLabel")

        self.scanGrid.addWidget(self.sizeLabel, 0, 0, 1, 1)

        self.sizeX = QLineEdit(ScanPanel)
        self.sizeX.setObjectName(u"sizeX")
        self.sizeX.setMaximumWidth(60)

        self.scanGrid.addWidget(self.sizeX, 0, 1, 1, 1)

        self.sizeXUnit = QLabel(ScanPanel)
        self.sizeXUnit.setObjectName(u"sizeXUnit")

        self.scanGrid.addWidget(self.sizeXUnit, 0, 2, 1, 1)

        self.sizeY = QLineEdit(ScanPanel)
        self.sizeY.setObjectName(u"sizeY")
        self.sizeY.setMaximumWidth(60)

        self.scanGrid.addWidget(self.sizeY, 0, 3, 1, 1)

        self.sizeYUnit = QLabel(ScanPanel)
        self.sizeYUnit.setObjectName(u"sizeYUnit")

        self.scanGrid.addWidget(self.sizeYUnit, 0, 4, 1, 1)

        self.stepLabel = QLabel(ScanPanel)
        self.stepLabel.setObjectName(u"stepLabel")

        self.scanGrid.addWidget(self.stepLabel, 1, 0, 1, 1)

        self.stepX = QLineEdit(ScanPanel)
        self.stepX.setObjectName(u"stepX")
        self.stepX.setMaximumWidth(60)

        self.scanGrid.addWidget(self.stepX, 1, 1, 1, 1)

        self.stepXUnit = QLabel(ScanPanel)
        self.stepXUnit.setObjectName(u"stepXUnit")

        self.scanGrid.addWidget(self.stepXUnit, 1, 2, 1, 1)

        self.stepY = QLineEdit(ScanPanel)
        self.stepY.setObjectName(u"stepY")
        self.stepY.setMaximumWidth(60)

        self.scanGrid.addWidget(self.stepY, 1, 3, 1, 1)

        self.stepYUnit = QLabel(ScanPanel)
        self.stepYUnit.setObjectName(u"stepYUnit")

        self.scanGrid.addWidget(self.stepYUnit, 1, 4, 1, 1)

        self.exposureLabel = QLabel(ScanPanel)
        self.exposureLabel.setObjectName(u"exposureLabel")

        self.scanGrid.addWidget(self.exposureLabel, 2, 0, 1, 3)

        self.exposure = QLineEdit(ScanPanel)
        self.exposure.setObjectName(u"exposure")
        self.exposure.setMaximumWidth(60)

        self.scanGrid.addWidget(self.exposure, 2, 3, 1, 1)

        self.exposureUnit = QLabel(ScanPanel)
        self.exposureUnit.setObjectName(u"exposureUnit")

        self.scanGrid.addWidget(self.exposureUnit, 2, 4, 1, 1)

        self.applyButton = QPushButton(ScanPanel)
        self.applyButton.setObjectName(u"applyButton")

        self.scanGrid.addWidget(self.applyButton, 2, 5, 1, 1)

        self.serpentine = QCheckBox(ScanPanel)
        self.serpentine.setObjectName(u"serpentine")

        self.scanGrid.addWidget(self.serpentine, 3, 0, 1, 6)

        self.scanGrid.setColumnStretch(5, 1)

        self.panelLayout.addLayout(self.scanGrid)

        self.scanStatus = QLabel(ScanPanel)
        self.scanStatus.setObjectName(u"scanStatus")
        self.scanStatus.setWordWrap(True)

        self.panelLayout.addWidget(self.scanStatus)

        QWidget.setTabOrder(self.sizeX, self.sizeY)
        QWidget.setTabOrder(self.sizeY, self.stepX)
        QWidget.setTabOrder(self.stepX, self.stepY)
        QWidget.setTabOrder(self.stepY, self.exposure)
        QWidget.setTabOrder(self.exposure, self.applyButton)
        QWidget.setTabOrder(self.applyButton, self.serpentine)

        self.retranslateUi(ScanPanel)

        QMetaObject.connectSlotsByName(ScanPanel)
    # setupUi

    def retranslateUi(self, ScanPanel):
        ScanPanel.setTitle(QCoreApplication.translate("ScanPanel", u"Scan area", None))
        self.sizeLabel.setText(QCoreApplication.translate("ScanPanel", u"Scan size   X", None))
        self.sizeXUnit.setText(QCoreApplication.translate("ScanPanel", u"\u00b5m   Y", None))
        self.sizeYUnit.setText(QCoreApplication.translate("ScanPanel", u"\u00b5m", None))
        self.stepLabel.setText(QCoreApplication.translate("ScanPanel", u"Step size   X", None))
        self.stepXUnit.setText(QCoreApplication.translate("ScanPanel", u"\u00b5m   Y", None))
        self.stepYUnit.setText(QCoreApplication.translate("ScanPanel", u"\u00b5m", None))
        self.exposureLabel.setText(QCoreApplication.translate("ScanPanel", u"Time per pixel", None))
#if QT_CONFIG(tooltip)
        self.exposureLabel.setToolTip(QCoreApplication.translate("ScanPanel", u"How long each step of the scan is held, 0.01 to 1000 ms", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(tooltip)
        self.exposure.setToolTip(QCoreApplication.translate("ScanPanel", u"How long each step of the scan is held, 0.01 to 1000 ms", None))
#endif // QT_CONFIG(tooltip)
        self.exposureUnit.setText(QCoreApplication.translate("ScanPanel", u"ms", None))
        self.applyButton.setText(QCoreApplication.translate("ScanPanel", u"Apply", None))
        self.serpentine.setText(QCoreApplication.translate("ScanPanel", u"Serpentine scan", None))
#if QT_CONFIG(tooltip)
        self.serpentine.setToolTip(QCoreApplication.translate("ScanPanel", u"Scan every other line backwards, instead of jumping back to the start of each line. Used at once, without Apply", None))
#endif // QT_CONFIG(tooltip)
        self.scanStatus.setProperty(u"status", QCoreApplication.translate("ScanPanel", u"muted", None))
    # retranslateUi

