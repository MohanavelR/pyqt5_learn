from PyQt5.QtWidgets import QApplication, QWidget,QMainWindow,QDialog,QPushButton
from PyQt5.QtGui import QIcon
from PyQt5 import uic
import  sys

class Button_Load(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("basic/button.ui",self)

        self.setWindowTitle("Button")
 
        self.create_button()
        self.setGeometry(0,200,400,400)
        button=self.findChild(QPushButton,"pushButton")
        button.clicked.connect(self.clicked_btn)


    def create_button(self):
        btn1=QPushButton("Click Me",self)
        
        # btn.move(200,200)
        btn1.setGeometry(100,100,100,40)
        btn1.setIcon(QIcon("basic/logo.jpg"))
        btn1.setStyleSheet("color:red;background-color:blue;border-radius:50px",)
        # ==================
        btn2=QPushButton("Click Me 2",self)
        btn2.setGeometry(100,200,100,40)
        btn2.setIcon(QIcon("basic/logo.jpg"))
        btn2.setEnabled(False)
    def clicked_btn(self):
        print("cliked...")      
      

        
        
app=QApplication([])
window=Button_Load()
window.show()
sys.exit(app.exec_())


