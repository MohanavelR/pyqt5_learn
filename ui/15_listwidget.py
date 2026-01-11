from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QListView,QListWidget
)
from PyQt5.QtGui import QIcon,QFont
import sys

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_list()
        self.list_widget.clicked.connect(self.item_selected)
        self.show()
    def item_selected(self):
        item=self.list_widget.currentItem().text()
        self.label.setText(str(item))
    def create_list(self):
        vbox=QVBoxLayout()
        self.list_widget=QListWidget()
        self.list_widget.insertItem(0,"Python")
        self.list_widget.insertItem(1,"Java")
        self.list_widget.insertItem(2,"C++")
        self.list_widget.insertItem(3,"JavaScript")
        self.list_widget.insertItem(4,"Html")
        vbox.addWidget(self.list_widget)
        self.label=QLabel(" No selected")
        vbox.addWidget(self.label)
        self.label.setFont(QFont("nimbus mono ps"))
        self.setLayout(vbox)
app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
