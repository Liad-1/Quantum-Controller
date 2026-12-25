# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tagger_settings_panel.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QGridLayout,
    QGroupBox, QLabel, QLineEdit, QSizePolicy,
    QWidget)

class Ui_TaggerSettingsPanel(object):
    def setupUi(self, TaggerSettingsPanel):
        if not TaggerSettingsPanel.objectName():
            TaggerSettingsPanel.setObjectName(u"TaggerSettingsPanel")
        self.grid = QGridLayout(TaggerSettingsPanel)
        self.grid.setObjectName(u"grid")
        self.channelLabel = QLabel(TaggerSettingsPanel)
        self.channelLabel.setObjectName(u"channelLabel")

        self.grid.addWidget(self.channelLabel, 0, 0, 1, 1)

        self.channel = QComboBox(TaggerSettingsPanel)
        self.channel.setObjectName(u"channel")

        self.grid.addWidget(self.channel, 0, 1, 1, 1)

        self.secondChannelLabel = QLabel(TaggerSettingsPanel)
        self.secondChannelLabel.setObjectName(u"secondChannelLabel")

        self.grid.addWidget(self.secondChannelLabel, 1, 0, 1, 1)

        self.secondChannel = QComboBox(TaggerSettingsPanel)
        self.secondChannel.addItem("")
        self.secondChannel.setObjectName(u"secondChannel")

        self.grid.addWidget(self.secondChannel, 1, 1, 1, 1)

        self.triggerLabel = QLabel(TaggerSettingsPanel)
        self.triggerLabel.setObjectName(u"triggerLabel")

        self.grid.addWidget(self.triggerLabel, 2, 0, 1, 1)

        self.trigger = QLineEdit(TaggerSettingsPanel)
        self.trigger.setObjectName(u"trigger")

        self.grid.addWidget(self.trigger, 2, 1, 1, 1)

        self.testSignal = QCheckBox(TaggerSettingsPanel)
        self.testSignal.setObjectName(u"testSignal")

        self.grid.addWidget(self.testSignal, 3, 0, 1, 2)


        self.retranslateUi(TaggerSettingsPanel)

        QMetaObject.connectSlotsByName(TaggerSettingsPanel)
    # setupUi

    def retranslateUi(self, TaggerSettingsPanel):
        TaggerSettingsPanel.setTitle(QCoreApplication.translate("TaggerSettingsPanel", u"Input settings", None))
        self.channelLabel.setText(QCoreApplication.translate("TaggerSettingsPanel", u"Channel", None))
        self.secondChannelLabel.setText(QCoreApplication.translate("TaggerSettingsPanel", u"Second channel", None))
        self.secondChannel.setItemText(0, QCoreApplication.translate("TaggerSettingsPanel", u"Off", None))

#if QT_CONFIG(tooltip)
        self.secondChannel.setToolTip(QCoreApplication.translate("TaggerSettingsPanel", u"Plot this channel too, below the first one. The settings below are those of the first.", None))
#endif // QT_CONFIG(tooltip)
        self.triggerLabel.setText(QCoreApplication.translate("TaggerSettingsPanel", u"Trigger level (V, Enter applies)", None))
        self.testSignal.setText(QCoreApplication.translate("TaggerSettingsPanel", u"Test signal (built in, no cable needed)", None))
    # retranslateUi

