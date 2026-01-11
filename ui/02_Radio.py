from PyQt5.QtWidgets import (QApplication, QDialog, QWidget, 
QMainWindow,QGroupBox,QRadioButton,QHBoxLayout , QVBoxLayout,QLabel)
from PyQt5.QtGui import QIcon
import sys

class Window(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_radiobtn()
      
        self.radio1=QRadioButton("Cricket")
        self.radio1.setChecked(True)
        self.radio2=QRadioButton("Kabadi")
        self.radio1.toggled.connect(self.select_sport)
        self.radio2.toggled.connect(self.select_sport)
        self.hbox=QHBoxLayout()
        self.vbox=QVBoxLayout()
       
        
        self.vbox.addWidget(self.groupbox)
        
        self.hbox.addWidget(self.radio1)
        self.hbox.addWidget(self.radio2)
        
        self.groupbox.setLayout(self.hbox)
        self.label=QLabel(self)
        self.vbox.addWidget(self.label)
        self.setLayout(self.vbox)
        
        self.show()
    def create_radiobtn(self):
        self.groupbox=QGroupBox("What is Your fav Sport?")
    def select_sport(self): 
        radio_button=self.sender()
        if(radio_button.isChecked()):  
            self.label.setText("You are selected:"+radio_button.text())

app = QApplication(sys.argv)


window = Window()


sys.exit(app.exec_())
