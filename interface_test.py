# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'test.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenuBar,
    QProgressBar, QPushButton, QSizePolicy, QSlider,
    QStatusBar, QTextBrowser, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(698, 705)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.btnIp = QPushButton(self.centralwidget)
        self.btnIp.setObjectName(u"btnIp")
        self.btnIp.setGeometry(QRect(490, 30, 191, 31))
        self.ipText = QTextBrowser(self.centralwidget)
        self.ipText.setObjectName(u"ipText")
        self.ipText.setGeometry(QRect(490, 0, 191, 31))
        palette = QPalette()
        brush = QBrush(QColor(201, 199, 219, 0))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.ipText.setPalette(palette)
        self.ipText.setAutoFillBackground(False)
        self.time = QLabel(self.centralwidget)
        self.time.setObjectName(u"time")
        self.time.setGeometry(QRect(10, 10, 121, 20))
        self.time.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time.setIndent(-1)
        self.play = QPushButton(self.centralwidget)
        self.play.setObjectName(u"play")
        self.play.setGeometry(QRect(190, 500, 100, 32))
        self.pause = QPushButton(self.centralwidget)
        self.pause.setObjectName(u"pause")
        self.pause.setGeometry(QRect(310, 500, 100, 32))
        self.stop = QPushButton(self.centralwidget)
        self.stop.setObjectName(u"stop")
        self.stop.setGeometry(QRect(430, 500, 100, 32))
        self.progressBar = QProgressBar(self.centralwidget)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setGeometry(QRect(190, 470, 331, 23))
        self.progressBar.setValue(0)
        self.progressBar.setInvertedAppearance(False)
        self.horizontalSlider = QSlider(self.centralwidget)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setGeometry(QRect(80, 580, 131, 25))
        self.horizontalSlider.setMaximum(10)
        self.horizontalSlider.setValue(5)
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)
        self.volume = QLabel(self.centralwidget)
        self.volume.setObjectName(u"volume")
        self.volume.setGeometry(QRect(80, 550, 121, 20))
        self.volume.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.volume.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.volume.setIndent(-1)
        self.cover = QLabel(self.centralwidget)
        self.cover.setObjectName(u"cover")
        self.cover.setGeometry(QRect(190, 120, 58, 16))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 698, 37))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.btnIp.setText(QCoreApplication.translate("MainWindow", u"Afficher mon IP", None))
        self.time.setText(QCoreApplication.translate("MainWindow", u"time", None))
        self.play.setText(QCoreApplication.translate("MainWindow", u"play", None))
        self.pause.setText(QCoreApplication.translate("MainWindow", u"pause", None))
        self.stop.setText(QCoreApplication.translate("MainWindow", u"stop", None))
        self.volume.setText(QCoreApplication.translate("MainWindow", u"Volume", None))
        self.cover.setText(QCoreApplication.translate("MainWindow", u"cover", None))
    # retranslateUi

