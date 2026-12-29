# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'photon_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGroupBox, QHBoxLayout,
    QLabel, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_PhotonPanel(object):
    def setupUi(self, PhotonPanel):
        if not PhotonPanel.objectName():
            PhotonPanel.setObjectName(u"PhotonPanel")
        self.panelLayout = QVBoxLayout(PhotonPanel)
        self.panelLayout.setObjectName(u"panelLayout")
        self.channelRow = QHBoxLayout()
        self.channelRow.setObjectName(u"channelRow")
        self.photonLabel = QLabel(PhotonPanel)
        self.photonLabel.setObjectName(u"photonLabel")

        self.channelRow.addWidget(self.photonLabel)

        self.photonChannel = QComboBox(PhotonPanel)
        self.photonChannel.setObjectName(u"photonChannel")

        self.channelRow.addWidget(self.photonChannel)

        self.pulseLabel = QLabel(PhotonPanel)
        self.pulseLabel.setObjectName(u"pulseLabel")

        self.channelRow.addWidget(self.pulseLabel)

        self.pulseChannel = QComboBox(PhotonPanel)
        self.pulseChannel.setObjectName(u"pulseChannel")

        self.channelRow.addWidget(self.pulseChannel)

        self.channelSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.channelRow.addItem(self.channelSpacer)

        self.channelRow.setStretch(4, 1)

        self.panelLayout.addLayout(self.channelRow)

        self.photonStatus = QLabel(PhotonPanel)
        self.photonStatus.setObjectName(u"photonStatus")
        self.photonStatus.setWordWrap(True)

        self.panelLayout.addWidget(self.photonStatus)


        self.retranslateUi(PhotonPanel)

        QMetaObject.connectSlotsByName(PhotonPanel)
    # setupUi

    def retranslateUi(self, PhotonPanel):
        PhotonPanel.setTitle(QCoreApplication.translate("PhotonPanel", u"Photon image (Time Tagger)", None))
        self.photonLabel.setText(QCoreApplication.translate("PhotonPanel", u"Photon channel", None))
#if QT_CONFIG(tooltip)
        self.photonChannel.setToolTip(QCoreApplication.translate("PhotonPanel", u"Time Tagger input of the photon detector; Off: no image", None))
#endif // QT_CONFIG(tooltip)
        self.pulseLabel.setText(QCoreApplication.translate("PhotonPanel", u"Pulse channel", None))
#if QT_CONFIG(tooltip)
        self.pulseChannel.setToolTip(QCoreApplication.translate("PhotonPanel", u"Time Tagger input that gets the mioDAQ's pulse at every step", None))
#endif // QT_CONFIG(tooltip)
        self.photonStatus.setProperty(u"status", QCoreApplication.translate("PhotonPanel", u"muted", None))
    # retranslateUi

