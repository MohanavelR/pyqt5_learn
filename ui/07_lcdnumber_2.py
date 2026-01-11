from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QLCDNumber,
QPushButton
)
from PyQt5.QtGui import QIcon
import sys
from PyQt5.QtCore import QTime,QTimer

import random






class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Window")
        
        self.setGeometry(200, 200, 400, 300)
        vbox=QVBoxLayout()
        self.lcd=QLCDNumber()

        self.lcd.setStyleSheet("background-color:yellow")
        
        vbox.addWidget(self.lcd)
        self.btn=QPushButton("Create random number")
        self.btn.setStyleSheet("background-color:red;color:white;font-weight:medium")
        self.btn.clicked.connect(self.generate_random_number)
        vbox.addWidget(self.btn)
        
        self.setLayout(vbox)

        self.show()
    def generate_random_number(self):
        number=random.randint(10000,99999)
        self.lcd.display(number)


       


app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
