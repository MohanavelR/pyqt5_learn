from PyQt5.QtWidgets import( 
QWidget,
QApplication,
QMainWindow,
QPushButton,

QGridLayout
)
import sys

class GridLayout(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100,100,400,400)
        self.gbox=QGridLayout()
        self.create_buttons()
        self.setLayout(self.gbox)
        
        self.show()
    def create_buttons(self):
        btn1=QPushButton("Click Me 1")
        self.gbox.addWidget(btn1,0,0)
        btn2=QPushButton("Click Me 2")  
        self.gbox.addWidget(btn2,0,1)
        btn3=QPushButton("Click Me 3") 
        self.gbox.addWidget(btn3,0,2)
        btn4=QPushButton("Click Me 4")
        self.gbox.addWidget(btn4,0,3) 
        btn1=QPushButton("Click Me 1")
        self.gbox.addWidget(btn1,0,0)
        btn2=QPushButton("Click Me 2")  
        self.gbox.addWidget(btn2,0,1)
        btn3=QPushButton("Click Me 3") 
        self.gbox.addWidget(btn3,0,2)
        btn4=QPushButton("Click Me 4")
        self.gbox.addWidget(btn4,0,3) 
app=QApplication([])
window=GridLayout()
sys.exit(app.exec_())


