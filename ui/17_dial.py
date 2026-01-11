from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QDial
)
from PyQt5.QtGui import QIcon
import sys






class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_dial()
        self.dial.valueChanged.connect(self.set_Value)
        self.dial.setMaximum(360)
        self.show()

    def set_Value(self):
        value=self.dial.value()
        self.label.setText(str(value))    
    def create_dial(self):
       vbox=QVBoxLayout()
       self.label=QLabel("1") 
       self.dial=QDial()
       vbox.addWidget(self.dial)
       vbox.addWidget(self.label)
       self.setLayout(vbox)

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
