from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget,QPushButton,QCalendarWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QLCDNumber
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
        uic.loadUi("ui/calender.ui",self)
        self.setGeometry(200, 200, 400, 300)
        self.calender=self.findChild(QCalendarWidget,"calender")
        self.label=self.findChild(QLabel,"label")
        self.calender.selectionChanged.connect(self.calender_date)
   
        self.show()
    def calender_date(self):
       selected_date=self.calender.selectedDate()
       date_to_str=str(selected_date.toPyDate())
       self.label.setText(date_to_str)


    def clear_number(self):
        self.lcd_number.display(0)
       

       


app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
