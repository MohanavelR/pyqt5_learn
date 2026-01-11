from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget,QPushButton, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QLCDNumber
)
from PyQt5.QtGui import QIcon
import sys
from PyQt5.QtCore import QTime,QTimer
from PyQt5 import uic
import random






class Window(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Window")
        uic.loadUi("ui/number_generator.ui",self)
        self.setGeometry(200, 200, 400, 300)
        self.lcd_number=self.findChild(QLCDNumber,"lcd_number")
        self.generate_btn=self.findChild(QPushButton,"create_btn")
        self.generate_btn.clicked.connect(self.genarate_number)
        self.clear_btn=self.findChild(QPushButton,"clear_btn")
        self.clear_btn.clicked.connect(self.clear_number)
        

        self.show()
    def genarate_number(self):
       random_number= random.randint(11111,99999)
       self.lcd_number.display(random_number)
       
    def clear_number(self):
        self.lcd_number.display(0)
       

       


app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
