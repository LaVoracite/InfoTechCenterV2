# This will being laying out the intro

#possible window?
import source
import tkinter as tk
import sys
import random
import timer
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QVBoxLayout, QProgressBar, QFrame, QButtonGroup, QPushButton, )
from PyQt5.QtCore import QTimer, Qt, QProcess
from PyQt5.QtGui import QFont
import Gasoline

STYLESHEET = """
QMainWindow {
    background-color: #9ec1a3;
}
QFrame#card {
    background-color: #38332c;
    border-radius: 14px;
    border: 1px solid #3b3d52;
}

QLabel#welcome {
    color: #9aa0b4;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 2px;
}
"""


class StartingWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TestObject")
        self.setStyleSheet(STYLESHEET)
        self.setFixedSize(720, 600)

        self.time = 0

        card = QFrame()
        card.setObjectName("card")
        card.setFixedSize(280, 220)



        card2 = QWidget()
        card2.setObjectName("Base")
        card2.setFixedSize(560, 440)

        self.init = QProgressBar()
        self.init.setRange(0, 100)
        self.init.setValue(self.time)
        #self.init.isTextVisible(False)

        self.gas = QtWidgets.QPushButton()
        

        welcome = QLabel()
        welcome.setObjectName("welcome")
        welcome.setText("Welcome and enjoy the ride.")
        welcome.setAlignment(Qt.AlignCenter)
        welcome.setFont(QFont("Cascadia Code", 4))
        

        card_layout = QVBoxLayout(card)
        card_layout.addStretch()
        card_layout.addWidget(welcome)
        card_layout.addSpacing(10)
        card_layout.addWidget(self.init)
        card_layout.addSpacing(8)
        card_layout.addWidget(self.gas)
        card_layout.addStretch()
        

        layout = QVBoxLayout()
        layout.addStretch
        layout.addWidget(card, alignment=Qt.AlignCenter)
        layout.addStretch()
        
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.initbar)
        self.timer.start(100)

        self.button.clicked.connect(self.gasolinestart)
    def initbar(self):
        if self.time < 100:
            self.time = max(0, self.time + 1)
            self.init.setValue(self.time)
        elif self.time == 100:
            self.init.hide
    def gasolinestart(self):
        if __name__ == '__main__':
            Gasoline.MainWindow




            
        

        
app = QApplication([])
window = StartingWindow()
window.show()
app.exec()