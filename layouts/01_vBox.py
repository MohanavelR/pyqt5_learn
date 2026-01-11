from PyQt5.QtWidgets import QWidget,QApplication,QMainWindow,QPushButton,QVBoxLayout
import sys

class ViewBoxLayout(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100,100,400,400)
        self.vbox=QVBoxLayout()
        self.create_buttons()
        self.setLayout(self.vbox)
        
        self.show()
    def create_buttons(self):
        btn1=QPushButton("Click Me 1")
        self.vbox.addWidget(btn1)
        btn2=QPushButton("Click Me 2")  
        self.vbox.addWidget(btn2)
        btn3=QPushButton("Click Me 3") 
        self.vbox.addWidget(btn3)
        btn4=QPushButton("Click Me 4")
        self.vbox.addWidget(btn4) 
app=QApplication([])
window=ViewBoxLayout()
sys.exit(app.exec_())


