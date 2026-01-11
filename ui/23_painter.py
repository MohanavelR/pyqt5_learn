from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel
)
from PyQt5.QtGui import QIcon,QPainter,QPen,QBrush
from PyQt5.QtCore import Qt
import sys



class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Window")
        self.setGeometry(200, 200, 700, 300)
        self.show()

    def paintEvent(self,event):
        painter=QPainter(self)
        painter.setPen(QPen(Qt.green,10,Qt.SolidLine))
        # painter.setBrush(QBrush(Qt.red,Qt.SolidPattern))
        painter.setBrush(QBrush(Qt.red,Qt.DiagCrossPattern))
        painter.drawRect(100,15,300,100)


app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
