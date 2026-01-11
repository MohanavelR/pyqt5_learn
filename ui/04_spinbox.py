from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QLineEdit
)
from PyQt5.QtGui import QIcon
import sys



class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_spinbox()
        self.show()
    def create_spinbox(self):
        hbox=QHBoxLayout()
        label=QLabel("Laptop price:")
        self.line_edit=QLineEdit()
        self.spinbox=QSpinBox()
        self.total_result=QLineEdit()
        self.spinbox.valueChanged.connect(self.spin_selected)
        hbox.addWidget(label)
        hbox.addWidget(self.line_edit)
        hbox.addWidget(self.spinbox)
        hbox.addWidget(self.total_result)
        self.setLayout(hbox) 

    def spin_selected(self):
        if self.line_edit.text()!=0:
            price=int(self.line_edit.text())
            totalPrice=self.spinbox.value() * price
            self.total_result.setText(str(totalPrice))
        else:
            print("value is Invaild")    
app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
