# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'tabs.ui'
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
from PySide6.QtWidgets import (QApplication, QHeaderView, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QStatusBar,
    QTabWidget, QTableWidget, QTableWidgetItem, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.tabs = QTabWidget(self.centralwidget)
        self.tabs.setObjectName(u"tabs")
        self.tabs.setGeometry(QRect(20, 30, 561, 491))
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.tableMain = QTableWidget(self.tab)
        self.tableMain.setObjectName(u"tableMain")
        self.tableMain.setGeometry(QRect(0, 0, 551, 421))
        self.refreshBtn = QPushButton(self.tab)
        self.refreshBtn.setObjectName(u"refreshBtn")
        self.refreshBtn.setGeometry(QRect(350, 430, 61, 24))
        self.addBtn = QPushButton(self.tab)
        self.addBtn.setObjectName(u"addBtn")
        self.addBtn.setGeometry(QRect(420, 430, 131, 24))
        self.tabs.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.nameEdit = QLineEdit(self.tab_2)
        self.nameEdit.setObjectName(u"nameEdit")
        self.nameEdit.setGeometry(QRect(20, 20, 113, 21))
        self.brandEdit = QLineEdit(self.tab_2)
        self.brandEdit.setObjectName(u"brandEdit")
        self.brandEdit.setGeometry(QRect(140, 20, 113, 21))
        self.priceEdit = QLineEdit(self.tab_2)
        self.priceEdit.setObjectName(u"priceEdit")
        self.priceEdit.setGeometry(QRect(260, 20, 113, 21))
        self.materialEdit = QLineEdit(self.tab_2)
        self.materialEdit.setObjectName(u"materialEdit")
        self.materialEdit.setGeometry(QRect(380, 20, 113, 21))
        self.addProductBtn = QPushButton(self.tab_2)
        self.addProductBtn.setObjectName(u"addProductBtn")
        self.addProductBtn.setGeometry(QRect(70, 50, 75, 24))
        self.saveBtn = QPushButton(self.tab_2)
        self.saveBtn.setObjectName(u"saveBtn")
        self.saveBtn.setGeometry(QRect(210, 50, 75, 24))
        self.delBtn = QPushButton(self.tab_2)
        self.delBtn.setObjectName(u"delBtn")
        self.delBtn.setGeometry(QRect(340, 50, 75, 24))
        self.adminTable = QTableWidget(self.tab_2)
        self.adminTable.setObjectName(u"adminTable")
        self.adminTable.setGeometry(QRect(10, 81, 521, 371))
        self.tabs.addTab(self.tab_2, "")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabs.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.refreshBtn.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0431\u043d\u043e\u0432\u0438\u0442\u044c", None))
        self.addBtn.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u043a\u0430\u0437\u0430\u0442\u044c \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u044b\u0439", None))
        self.tabs.setTabText(self.tabs.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"Tab 1", None))
        self.nameEdit.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.brandEdit.setText(QCoreApplication.translate("MainWindow", u"\u0411\u0440\u0435\u043d\u0434", None))
        self.priceEdit.setText(QCoreApplication.translate("MainWindow", u"\u0426\u0435\u043d\u0430", None))
        self.materialEdit.setText(QCoreApplication.translate("MainWindow", u"\u041c\u0430\u0442\u0435\u0440\u0438\u0430\u043b", None))
        self.addProductBtn.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c", None))
        self.saveBtn.setText(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c", None))
        self.delBtn.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0434\u0430\u043b\u0438\u0442\u044c", None))
        self.tabs.setTabText(self.tabs.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"Tab 2", None))
    # retranslateUi

