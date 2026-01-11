from PyQt5.QtWidgets import QWidget,QApplication,QMainWindow,QPushButton,QVBoxLayout
import sys
from PyQt5 import uic
class HBoxLayout(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100,100,400,400)
        uic.loadUi("layouts/hbox.ui",self)
        self.btn1=self.findChild(QPushButton,"pushButton")
        self.btn2=self.findChild(QPushButton,"pushButton_2")
        self.btn3=self.findChild(QPushButton,"pushButton_3")
        self.btn4=self.findChild(QPushButton,"pushButton_4")
        self.setButtonActions() 
        self.show()
    def setButtonActions(self):
        self.btn1.clicked.connect(lambda _:self.clicked_btn(1))   
        self.btn2.clicked.connect(lambda _:self.clicked_btn(2))   
        self.btn3.clicked.connect(lambda _:self.clicked_btn(3))   
        self.btn4.clicked.connect(lambda _:self.clicked_btn(4))    
    def clicked_btn(self,button_num):
        print("I am Clicked...",button_num)

app=QApplication([])
window=HBoxLayout()
sys.exit(app.exec_())


