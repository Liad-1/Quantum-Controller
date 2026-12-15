# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'properties_panel.ui'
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
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_PropertiesPanel(object):
    def setupUi(self, PropertiesPanel):
        if not PropertiesPanel.objectName():
            PropertiesPanel.setObjectName(u"PropertiesPanel")
        self.panelLayout = QVBoxLayout(PropertiesPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.topRow = QHBoxLayout()
        self.topRow.setObjectName(u"topRow")
        self.filter = QLineEdit(PropertiesPanel)
        self.filter.setObjectName(u"filter")
        self.filter.setClearButtonEnabled(True)

        self.topRow.addWidget(self.filter)

        self.readButton = QPushButton(PropertiesPanel)
        self.readButton.setObjectName(u"readButton")

        self.topRow.addWidget(self.readButton)


        self.panelLayout.addLayout(self.topRow)

        self.failed = QLabel(PropertiesPanel)
        self.failed.setObjectName(u"failed")
        self.failed.setWordWrap(True)
        self.failed.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.panelLayout.addWidget(self.failed)

        self.tableLayout = QVBoxLayout()
        self.tableLayout.setObjectName(u"tableLayout")

        self.panelLayout.addLayout(self.tableLayout)

        self.placeholder = QLabel(PropertiesPanel)
        self.placeholder.setObjectName(u"placeholder")

        self.panelLayout.addWidget(self.placeholder)


        self.retranslateUi(PropertiesPanel)

        QMetaObject.connectSlotsByName(PropertiesPanel)
    # setupUi

    def retranslateUi(self, PropertiesPanel):
        PropertiesPanel.setTitle(QCoreApplication.translate("PropertiesPanel", u"Read", None))
        self.filter.setPlaceholderText(QCoreApplication.translate("PropertiesPanel", u"Filter by device or property name\u2026", None))
        self.readButton.setText(QCoreApplication.translate("PropertiesPanel", u"Read all", None))
        self.failed.setProperty(u"status", QCoreApplication.translate("PropertiesPanel", u"warn", None))
        self.placeholder.setProperty(u"status", QCoreApplication.translate("PropertiesPanel", u"muted", None))
        self.placeholder.setText(QCoreApplication.translate("PropertiesPanel", u"Connect to the microscope to see its properties.", None))
    # retranslateUi

