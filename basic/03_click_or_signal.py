from PyQt5.QtWidgets import QApplication, QWidget,QMainWindow,QDialog,QPushButton
from PyQt5.QtGui import QIcon
import  sys

class ButtonClick(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Button")
        self.create_button()
        self.setGeometry(0,200,400,400)
        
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
        btn2.clicked.connect(self.click_btn)
    def click_btn(self):
        print("Clicked...")
      
        
        
app=QApplication([])
window=ButtonClick()
window.show()
sys.exit(app.exec_())


