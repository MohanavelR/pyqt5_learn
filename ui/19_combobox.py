from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QComboBox
)
from PyQt5.QtGui import QIcon
import sys

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_combo_box()
        self.combo_box.currentTextChanged.connect(self.select_item)
        self.show()
    def select_item(self):
       selected_item= self.combo_box.currentText()   
       self.label.setText(str(selected_item)) 
    def create_combo_box(self):
         vbox=QVBoxLayout()
         self.combo_box=QComboBox()
         self.combo_box.addItem("Python")
         self.combo_box.addItem("Java")
         self.combo_box.addItem("JavaScript")
         self.combo_box.addItem("Html")
         self.combo_box.addItem("Css")
         self.label=QLabel("No seleted")
         vbox.addWidget(self.combo_box)
         vbox.addWidget(self.label)
         self.setLayout(vbox)  

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
