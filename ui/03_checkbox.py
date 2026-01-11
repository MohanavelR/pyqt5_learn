from PyQt5.QtWidgets import (QApplication, QDialog, QWidget, QMainWindow,
QCheckBox,QLabel,QHBoxLayout,QVBoxLayout)
from PyQt5.QtGui import QIcon
import sys


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("")
        self.setGeometry(200, 200, 300, 200)
        self.create_checkbox()        
        self.show()
   
    def create_checkbox(self):
        hbox=QHBoxLayout()
        self.check1=QCheckBox("Cricket")
        self.check2=QCheckBox("Kabadi")
        self.check3=QCheckBox("Football")
        self.check1.stateChanged.connect(self.item_selected)
        self.check2.stateChanged.connect(self.item_selected)
        self.check3.stateChanged.connect(self.item_selected)
        hbox.addWidget(self.check1)
        hbox.addWidget(self.check2)
        hbox.addWidget(self.check3)
        vbox=QVBoxLayout()
        self.label=QLabel("Hello")
        vbox.addWidget(self.label)
        vbox.addLayout(hbox)
        self.setLayout(vbox)

    def item_selected(self):
        value=""
        if self.check1.isChecked():
           value=self.check1.text()
        if self.check2.isChecked():
           value=self.check2.text()       
        if self.check3.isChecked():
           value=self.check3.text()
        self.label.setText(value)
        
app = QApplication(sys.argv)


window = Window()


sys.exit(app.exec_())
