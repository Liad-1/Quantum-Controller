# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'waveform_generator_page.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_WaveformGeneratorPage(object):
    def setupUi(self, WaveformGeneratorPage):
        if not WaveformGeneratorPage.objectName():
            WaveformGeneratorPage.setObjectName(u"WaveformGeneratorPage")
        self.pageLayout = QVBoxLayout(WaveformGeneratorPage)
        self.pageLayout.setObjectName(u"pageLayout")
        self.generatorRow = QHBoxLayout()
        self.generatorRow.setObjectName(u"generatorRow")
        self.generatorLabel = QLabel(WaveformGeneratorPage)
        self.generatorLabel.setObjectName(u"generatorLabel")

        self.generatorRow.addWidget(self.generatorLabel)

        self.generator = QComboBox(WaveformGeneratorPage)
        self.generator.setObjectName(u"generator")
        self.generator.setMinimumWidth(140)

        self.generatorRow.addWidget(self.generator)

        self.generatorSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.generatorRow.addItem(self.generatorSpacer)


        self.pageLayout.addLayout(self.generatorRow)

        self.deviceRow = QHBoxLayout()
        self.deviceRow.setObjectName(u"deviceRow")
        self.panelsLayout = QVBoxLayout()
        self.panelsLayout.setObjectName(u"panelsLayout")

        self.deviceRow.addLayout(self.panelsLayout)

        self.deviceSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.deviceRow.addItem(self.deviceSpacer)


        self.pageLayout.addLayout(self.deviceRow)

        self.outputsRow = QHBoxLayout()
        self.outputsRow.setObjectName(u"outputsRow")
        self.analogBox = QGroupBox(WaveformGeneratorPage)
        self.analogBox.setObjectName(u"analogBox")
        self.analogLayout = QVBoxLayout(self.analogBox)
        self.analogLayout.setObjectName(u"analogLayout")
        self.analogChannels = QHBoxLayout()
        self.analogChannels.setObjectName(u"analogChannels")

        self.analogLayout.addLayout(self.analogChannels)

        self.startRow = QHBoxLayout()
        self.startRow.setObjectName(u"startRow")
        self.startButton = QPushButton(self.analogBox)
        self.startButton.setObjectName(u"startButton")

        self.startRow.addWidget(self.startButton)

        self.startSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.startRow.addItem(self.startSpacer)


        self.analogLayout.addLayout(self.startRow)

        self.outputStatus = QLabel(self.analogBox)
        self.outputStatus.setObjectName(u"outputStatus")
        self.outputStatus.setWordWrap(True)

        self.analogLayout.addWidget(self.outputStatus)


        self.outputsRow.addWidget(self.analogBox)

        self.digitalBox = QGroupBox(WaveformGeneratorPage)
        self.digitalBox.setObjectName(u"digitalBox")
        self.digitalLayout = QVBoxLayout(self.digitalBox)
        self.digitalLayout.setObjectName(u"digitalLayout")
        self.digitalGrid = QGridLayout()
        self.digitalGrid.setObjectName(u"digitalGrid")

        self.digitalLayout.addLayout(self.digitalGrid)

        self.digitalHint = QLabel(self.digitalBox)
        self.digitalHint.setObjectName(u"digitalHint")
        self.digitalHint.setWordWrap(True)

        self.digitalLayout.addWidget(self.digitalHint)

        self.digitalSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.digitalLayout.addItem(self.digitalSpacer)


        self.outputsRow.addWidget(self.digitalBox)

        self.outputsSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.outputsRow.addItem(self.outputsSpacer)

        self.outputsRow.setStretch(2, 1)

        self.pageLayout.addLayout(self.outputsRow)

        self.pageSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.pageLayout.addItem(self.pageSpacer)


        self.retranslateUi(WaveformGeneratorPage)

        QMetaObject.connectSlotsByName(WaveformGeneratorPage)
    # setupUi

    def retranslateUi(self, WaveformGeneratorPage):
        self.generatorLabel.setText(QCoreApplication.translate("WaveformGeneratorPage", u"Generator", None))
#if QT_CONFIG(tooltip)
        self.generator.setToolTip(QCoreApplication.translate("WaveformGeneratorPage", u"Greyed out: no device of that kind found (press Refresh)", None))
#endif // QT_CONFIG(tooltip)
        self.analogBox.setTitle(QCoreApplication.translate("WaveformGeneratorPage", u"Analog outputs", None))
        self.startButton.setText(QCoreApplication.translate("WaveformGeneratorPage", u"Start output", None))
        self.outputStatus.setProperty(u"status", QCoreApplication.translate("WaveformGeneratorPage", u"muted", None))
        self.outputStatus.setText(QCoreApplication.translate("WaveformGeneratorPage", u"Not playing", None))
        self.digitalBox.setTitle(QCoreApplication.translate("WaveformGeneratorPage", u"Digital lines", None))
        self.digitalHint.setProperty(u"status", QCoreApplication.translate("WaveformGeneratorPage", u"muted", None))
        self.digitalHint.setText(QCoreApplication.translate("WaveformGeneratorPage", u"Choose LOW or HIGH for a line; it applies at once. A line is driven only once set.", None))
        pass
    # retranslateUi

