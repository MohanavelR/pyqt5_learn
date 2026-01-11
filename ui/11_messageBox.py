from PyQt5.QtWidgets import (QApplication, QPushButton,
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QMessageBox
)
from PyQt5.QtGui import QIcon
import sys

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_messageBox()
        self.show()
    def create_messageBox(self):
        hbox=QHBoxLayout()
        warn=QPushButton("Warning")
        warn.clicked.connect(lambda _: QMessageBox.warning(self,"Warning","Are sure To delete"))
        info=QPushButton("Info")
        info.clicked.connect(lambda _: QMessageBox.information(self,"Information","This is  Information"))
        about=QPushButton("About")
        about.clicked.connect(lambda _: QMessageBox.about(self,"About","This About"))
        yes_or_no=QPushButton("Yes/No")
        yes_or_no.clicked.connect(self.confirm)
        
        hbox.addWidget(warn)
        hbox.addWidget(info)
        hbox.addWidget(about)
        hbox.addWidget(yes_or_no)
        self.setLayout(hbox)

    def confirm(self):
       message=QMessageBox.question(self,"Cofirm","Do You like python?",QMessageBox.Yes | QMessageBox.No)
       if message==QMessageBox.Yes:
            print("Conform...")
       else:
         print("Not Confirm")
    # end def

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
