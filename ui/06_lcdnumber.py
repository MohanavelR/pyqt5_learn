from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QLCDNumber
)
from PyQt5.QtGui import QIcon
import sys
from PyQt5.QtCore import QTime,QTimer







class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Window")
        
        self.setGeometry(200, 200, 400, 300)
        timer=QTimer()
        timer.timeout.connect(self.lcd_number)
        timer.start(1000)
        self.lcd_number()
        

        self.show()
    def lcd_number(self):
       vbox=QVBoxLayout()
       lcb=QLCDNumber()
       vbox.addWidget(lcb)
       time=QTime.currentTime().toString("hh:mm")
       lcb.display(time)

       self.setLayout(vbox)
       

       


app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
