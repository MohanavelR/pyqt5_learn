from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel
)
from PyQt5.QtGui import QIcon,QPainter,QPen,QBrush
from PyQt5.QtCore import Qt
import sys





class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.show()
    def paintEvent(self,event):
        painter=QPainter(self)
        painter.setPen(QPen(Qt.black,4,Qt.SolidLine))
        # painter.setBrush(QBrush(Qt.blue,Qt.SolidPattern))
        painter.setBrush(QBrush(Qt.blue,Qt.Dense6Pattern))
        painter.drawEllipse(100,100,400,200)

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
