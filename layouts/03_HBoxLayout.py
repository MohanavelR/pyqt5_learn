from PyQt5.QtWidgets import QWidget,QApplication,QMainWindow,QPushButton,QVBoxLayout,QHBoxLayout
import sys

class HBoxLayout(QWidget):
    def __init__(self):
        super().__init__()
        # self.setGeometry(100,100,400,400)
        self.hbox=QHBoxLayout()
        self.create_buttons()
        self.setLayout(self.hbox)
        
        self.show()
    def create_buttons(self):
        btn1=QPushButton("Click Me 1")
        self.hbox.addWidget(btn1)
        btn2=QPushButton("Click Me 2")  
        self.hbox.addWidget(btn2)
        btn3=QPushButton("Click Me 3") 
        self.hbox.addWidget(btn3)
        btn4=QPushButton("Click Me 4")
        self.hbox.addWidget(btn4) 
app=QApplication([])
window=HBoxLayout()
sys.exit(app.exec_())


