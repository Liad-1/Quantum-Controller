# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coolled_outputs_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QDoubleSpinBox, QGridLayout,
    QGroupBox, QLabel, QSizePolicy, QWidget)

class Ui_CoolLEDOutputsPanel(object):
    def setupUi(self, CoolLEDOutputsPanel):
        if not CoolLEDOutputsPanel.objectName():
            CoolLEDOutputsPanel.setObjectName(u"CoolLEDOutputsPanel")
        self.grid = QGridLayout(CoolLEDOutputsPanel)
        self.grid.setObjectName(u"grid")
        self.note = QLabel(CoolLEDOutputsPanel)
        self.note.setObjectName(u"note")
        self.note.setWordWrap(True)

        self.grid.addWidget(self.note, 0, 0, 1, 3)

        self.labelE = QLabel(CoolLEDOutputsPanel)
        self.labelE.setObjectName(u"labelE")

        self.grid.addWidget(self.labelE, 1, 0, 1, 1)

        self.ttlE = QCheckBox(CoolLEDOutputsPanel)
        self.ttlE.setObjectName(u"ttlE")

        self.grid.addWidget(self.ttlE, 1, 1, 1, 1)

        self.voltsE = QDoubleSpinBox(CoolLEDOutputsPanel)
        self.voltsE.setObjectName(u"voltsE")
        self.voltsE.setDecimals(1)
        self.voltsE.setMaximum(10.000000000000000)
        self.voltsE.setSingleStep(0.100000000000000)
        self.voltsE.setKeyboardTracking(False)

        self.grid.addWidget(self.voltsE, 1, 2, 1, 1)

        self.labelF = QLabel(CoolLEDOutputsPanel)
        self.labelF.setObjectName(u"labelF")

        self.grid.addWidget(self.labelF, 2, 0, 1, 1)

        self.ttlF = QCheckBox(CoolLEDOutputsPanel)
        self.ttlF.setObjectName(u"ttlF")

        self.grid.addWidget(self.ttlF, 2, 1, 1, 1)

        self.voltsF = QDoubleSpinBox(CoolLEDOutputsPanel)
        self.voltsF.setObjectName(u"voltsF")
        self.voltsF.setDecimals(1)
        self.voltsF.setMaximum(10.000000000000000)
        self.voltsF.setSingleStep(0.100000000000000)
        self.voltsF.setKeyboardTracking(False)

        self.grid.addWidget(self.voltsF, 2, 2, 1, 1)

        self.labelG = QLabel(CoolLEDOutputsPanel)
        self.labelG.setObjectName(u"labelG")

        self.grid.addWidget(self.labelG, 3, 0, 1, 1)

        self.ttlG = QCheckBox(CoolLEDOutputsPanel)
        self.ttlG.setObjectName(u"ttlG")

        self.grid.addWidget(self.ttlG, 3, 1, 1, 1)

        self.voltsG = QDoubleSpinBox(CoolLEDOutputsPanel)
        self.voltsG.setObjectName(u"voltsG")
        self.voltsG.setDecimals(1)
        self.voltsG.setMaximum(10.000000000000000)
        self.voltsG.setSingleStep(0.100000000000000)
        self.voltsG.setKeyboardTracking(False)

        self.grid.addWidget(self.voltsG, 3, 2, 1, 1)

        self.labelH = QLabel(CoolLEDOutputsPanel)
        self.labelH.setObjectName(u"labelH")

        self.grid.addWidget(self.labelH, 4, 0, 1, 1)

        self.ttlH = QCheckBox(CoolLEDOutputsPanel)
        self.ttlH.setObjectName(u"ttlH")

        self.grid.addWidget(self.ttlH, 4, 1, 1, 1)

        self.voltsH = QDoubleSpinBox(CoolLEDOutputsPanel)
        self.voltsH.setObjectName(u"voltsH")
        self.voltsH.setDecimals(1)
        self.voltsH.setMaximum(10.000000000000000)
        self.voltsH.setSingleStep(0.100000000000000)
        self.voltsH.setKeyboardTracking(False)

        self.grid.addWidget(self.voltsH, 4, 2, 1, 1)


        self.retranslateUi(CoolLEDOutputsPanel)

        QMetaObject.connectSlotsByName(CoolLEDOutputsPanel)
    # setupUi

    def retranslateUi(self, CoolLEDOutputsPanel):
        CoolLEDOutputsPanel.setTitle(QCoreApplication.translate("CoolLEDOutputsPanel", u"Rear outputs E-H (25-way connector)", None))
        self.note.setProperty(u"status", QCoreApplication.translate("CoolLEDOutputsPanel", u"muted", None))
        self.note.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"Signals for other equipment: a TTL line and a 0-10 V analogue voltage per output. The unit can't report them, so this shows what the app last set.", None))
        self.labelE.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output E", None))
        self.ttlE.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"TTL high", None))
#if QT_CONFIG(tooltip)
        self.ttlE.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Ticked: output E's TTL line is high, unticked: low.", None))
#endif // QT_CONFIG(tooltip)
        self.voltsE.setSuffix(QCoreApplication.translate("CoolLEDOutputsPanel", u" V", None))
#if QT_CONFIG(tooltip)
        self.voltsE.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output E's analogue voltage, 0-10 V in 0.1 V steps: type a value and press Enter.", None))
#endif // QT_CONFIG(tooltip)
        self.labelF.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output F", None))
        self.ttlF.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"TTL high", None))
#if QT_CONFIG(tooltip)
        self.ttlF.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Ticked: output F's TTL line is high, unticked: low.", None))
#endif // QT_CONFIG(tooltip)
        self.voltsF.setSuffix(QCoreApplication.translate("CoolLEDOutputsPanel", u" V", None))
#if QT_CONFIG(tooltip)
        self.voltsF.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output F's analogue voltage, 0-10 V in 0.1 V steps: type a value and press Enter.", None))
#endif // QT_CONFIG(tooltip)
        self.labelG.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output G", None))
        self.ttlG.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"TTL high", None))
#if QT_CONFIG(tooltip)
        self.ttlG.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Ticked: output G's TTL line is high, unticked: low.", None))
#endif // QT_CONFIG(tooltip)
        self.voltsG.setSuffix(QCoreApplication.translate("CoolLEDOutputsPanel", u" V", None))
#if QT_CONFIG(tooltip)
        self.voltsG.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output G's analogue voltage, 0-10 V in 0.1 V steps: type a value and press Enter.", None))
#endif // QT_CONFIG(tooltip)
        self.labelH.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output H", None))
        self.ttlH.setText(QCoreApplication.translate("CoolLEDOutputsPanel", u"TTL high", None))
#if QT_CONFIG(tooltip)
        self.ttlH.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Ticked: output H's TTL line is high, unticked: low.", None))
#endif // QT_CONFIG(tooltip)
        self.voltsH.setSuffix(QCoreApplication.translate("CoolLEDOutputsPanel", u" V", None))
#if QT_CONFIG(tooltip)
        self.voltsH.setToolTip(QCoreApplication.translate("CoolLEDOutputsPanel", u"Output H's analogue voltage, 0-10 V in 0.1 V steps: type a value and press Enter.", None))
#endif // QT_CONFIG(tooltip)
    # retranslateUi

