# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(500, 185)
        MainWindow.setMinimumSize(QSize(500, 185))
        MainWindow.setMaximumSize(QSize(500, 185))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.lineEdit_path = QLineEdit(self.centralwidget)
        self.lineEdit_path.setObjectName(u"lineEdit_path")
        self.lineEdit_path.setEnabled(True)
        self.lineEdit_path.setReadOnly(True)

        self.gridLayout.addWidget(self.lineEdit_path, 2, 0, 1, 1)

        self.lineEdit_url = QLineEdit(self.centralwidget)
        self.lineEdit_url.setObjectName(u"lineEdit_url")

        self.gridLayout.addWidget(self.lineEdit_url, 1, 0, 1, 1)

        self.label_url = QLabel(self.centralwidget)
        self.label_url.setObjectName(u"label_url")

        self.gridLayout.addWidget(self.label_url, 0, 0, 1, 1)

        self.pushButton_path = QPushButton(self.centralwidget)
        self.pushButton_path.setObjectName(u"pushButton_path")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton_path.sizePolicy().hasHeightForWidth())
        self.pushButton_path.setSizePolicy(sizePolicy)
        font = QFont()
        font.setPointSize(12)
        font.setBold(False)
        self.pushButton_path.setFont(font)
        icon = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.FolderOpen))
        self.pushButton_path.setIcon(icon)
        self.pushButton_path.setIconSize(QSize(24, 24))

        self.gridLayout.addWidget(self.pushButton_path, 2, 1, 1, 1)

        self.pushButton_start = QPushButton(self.centralwidget)
        self.pushButton_start.setObjectName(u"pushButton_start")

        self.gridLayout.addWidget(self.pushButton_start, 3, 1, 1, 1)

        self.label_result = QLabel(self.centralwidget)
        self.label_result.setObjectName(u"label_result")

        self.gridLayout.addWidget(self.label_result, 3, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 500, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lineEdit_path.setText("")
        self.lineEdit_url.setText("")
        self.label_url.setText(QCoreApplication.translate("MainWindow", u"Please Enter Url = ", None))
        self.pushButton_path.setText("")
        self.pushButton_start.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.label_result.setText("")
    # retranslateUi

