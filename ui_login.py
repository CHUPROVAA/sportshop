# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(214, 238)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        self.centralwidget.setFont(font)
        self.centralwidget.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.labelLogin = QLabel(self.centralwidget)
        self.labelLogin.setObjectName(u"labelLogin")
        self.labelLogin.setGeometry(QRect(40, 30, 49, 16))
        self.labelPass = QLabel(self.centralwidget)
        self.labelPass.setObjectName(u"labelPass")
        self.labelPass.setGeometry(QRect(40, 80, 49, 16))
        self.loginEdit = QLineEdit(self.centralwidget)
        self.loginEdit.setObjectName(u"loginEdit")
        self.loginEdit.setGeometry(QRect(40, 50, 113, 21))
        self.passEdit = QLineEdit(self.centralwidget)
        self.passEdit.setObjectName(u"passEdit")
        self.passEdit.setGeometry(QRect(40, 100, 113, 21))
        self.passEdit.setEchoMode(QLineEdit.EchoMode.Password)
        self.loginBtn = QPushButton(self.centralwidget)
        self.loginBtn.setObjectName(u"loginBtn")
        self.loginBtn.setGeometry(QRect(80, 130, 75, 24))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.labelLogin.setText(QCoreApplication.translate("MainWindow", u"\u041b\u043e\u0433\u0438\u043d", None))
        self.labelPass.setText(QCoreApplication.translate("MainWindow", u"\u041f\u0430\u0440\u043e\u043b\u044c", None))
        self.loginEdit.setText("")
        self.loginBtn.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043e\u0439\u0442\u0438", None))
    # retranslateUi

