from PyQt5.QtWidgets import QWidget, QApplication,QPushButton,QLabel,QLineEdit
from PyQt5 import uic
from PyQt5.QtGui import QFont
import sys


class LineEdit(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/Qlabel&LineEdit.ui",self)
        self.result_label=self.findChild(QLabel,"label_2") 
        self.result_label.setFont(QFont("Nimbus mono ps",15))
        self.result_btn=self.findChild(QPushButton,"pushButton")
        self.line_input=self.findChild(QLineEdit,"lineEdit")
        self.result_btn.clicked.connect(self.click_result_btn)
        self.show()
    def click_result_btn(self):
        name=self.line_input.text()
        if name:
            self.result_label.setText(name)
        else:
            print("Fill the Fields")
        

app=QApplication([])
window=LineEdit()
sys.exit(app.exec_())

