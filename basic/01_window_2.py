from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel
)
from PyQt5.QtGui import QIcon
import sys

"""
QWidget      → Base class of all UI elements (buttons, inputs, containers)
QDialog      → Used for short-term interaction (login, settings, confirmation)
QMainWindow  → Used for main application windows (menus, toolbars, status bar)
"""





class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.show()



app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
