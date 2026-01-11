from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel
)
from PyQt5.QtGui import QIcon,QPainter,QPen,QBrush,QPolygon
from PyQt5.QtCore import Qt,QRectF,QPoint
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
        painter.setBrush(QBrush(Qt.blue,Qt.SolidPattern))
        
        poins=QPolygon([
            QPoint(10,10),
            QPoint(10,100),
            QPoint(100,10),
            QPoint(100,100)
        ])
        painter.drawPolygon(poins)
        # painter.setPen(QPen(Qt.black,4,Qt.SolidLine))
        # painter.setBrush(QBrush(Qt.blue,Qt.SolidPattern))
        # painter.setBrush(QBrush(Qt.blue,Qt.Dense6Pattern))
        # rect=QRectF(100,150,250,25)
        # painter.drawText(100,100,"Hello")
        # painter.drawRect(rect)
        # painter.drawText(rect,Qt.AlignCenter,"PyQt5")

        # doc=QTextDocument()
        # rect2=QRectF(0,0,250,250)
        # doc.setTextWidth(rect2.width())
        # doc.setHtml("<strong>Hello</strong>")
        # doc.drawContents(painter,rect2)

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
