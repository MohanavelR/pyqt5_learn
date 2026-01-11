from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QSlider
)
from PyQt5.QtGui import QIcon
from PyQt5 import uic
from PyQt5.QtCore import Qt
import sys

# Qt.Horizontal
# Qt.Vertical




class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        uic.loadUi("ui/slider.ui",self)
        self.setGeometry(200, 200, 700, 800)
        self.finding_child()
        # self.hslider.setTickInterval(10)
        # self.vslider.setTickInterval(10)
        self.hslider.valueChanged.connect(lambda _: self.changed_value(self.hlabel,self.hslider))
        self.vslider.valueChanged.connect(lambda _: self.changed_value(self.vlabel,self.vslider))
        self.show()
    def changed_value(self,label,slider):
        value=slider.value()
        label.setText(str(value))

    def finding_child(self):
        self.vslider=self.findChild(QSlider,"vslider")
        self.hslider=self.findChild(QSlider,"hslider")
        self.vlabel=self.findChild(QLabel,"vlabel") 
        self.hlabel=self.findChild(QLabel,"hlabel") 
     

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
