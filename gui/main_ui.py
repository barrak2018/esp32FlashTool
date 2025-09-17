# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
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
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(347, 281)
        MainWindow.setMaximumSize(QSize(347, 281))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMaximumSize(QSize(16777215, 60))
        self.horizontalLayout = QHBoxLayout(self.groupBox)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout.addWidget(self.label_2)

        self.port_selector = QComboBox(self.groupBox)
        self.port_selector.setObjectName(u"port_selector")
        self.port_selector.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.horizontalLayout.addWidget(self.port_selector)


        self.verticalLayout.addWidget(self.groupBox)

        self.groupBox1 = QGroupBox(self.centralwidget)
        self.groupBox1.setObjectName(u"groupBox1")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox1)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.widget = QWidget(self.groupBox1)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")

        self.horizontalLayout_2.addWidget(self.label)

        self.firmware_label = QLineEdit(self.widget)
        self.firmware_label.setObjectName(u"firmware_label")
        self.firmware_label.setReadOnly(True)

        self.horizontalLayout_2.addWidget(self.firmware_label)

        self.firmware_selector = QPushButton(self.widget)
        self.firmware_selector.setObjectName(u"firmware_selector")

        self.horizontalLayout_2.addWidget(self.firmware_selector)


        self.verticalLayout_2.addWidget(self.widget)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.erase_button = QPushButton(self.groupBox1)
        self.erase_button.setObjectName(u"erase_button")

        self.verticalLayout_2.addWidget(self.erase_button)

        self.flash_button = QPushButton(self.groupBox1)
        self.flash_button.setObjectName(u"flash_button")

        self.verticalLayout_2.addWidget(self.flash_button)


        self.verticalLayout.addWidget(self.groupBox1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.port_selector.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"esp32 Flash Tool v-1.0", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Puerto", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Select", None))
        self.groupBox1.setTitle(QCoreApplication.translate("MainWindow", u"Flash Tools", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Firmware", None))
        self.firmware_selector.setText(QCoreApplication.translate("MainWindow", u"Selcect", None))
        self.erase_button.setText(QCoreApplication.translate("MainWindow", u"Erase Flash", None))
        self.flash_button.setText(QCoreApplication.translate("MainWindow", u"Flash", None))
    # retranslateUi

