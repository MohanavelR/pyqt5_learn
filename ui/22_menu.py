from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,QHBoxLayout,QVBoxLayout,QLabel,QMenu,QAction,
)
from PyQt5.QtGui import QIcon
import sys



class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QMainWindow Example")
        self.setGeometry(200, 200, 400, 300)
        self.create_menu()
        self.show()
    def create_menu(self):
        main_menu=self.menuBar()
        file_menu=main_menu.addMenu("File")
        new_action=QAction(text="New",parent=self)
        new_action.setShortcut("Ctrl+N")
        file_menu.addAction(new_action)
        file_menu.addSeparator()
        copy_action=QAction(text="Copy",parent=self)
        copy_action.setShortcut("Ctrl+C")
        file_menu.addAction(copy_action)
        paste_action=QAction(text="Paste",parent=self)
        paste_action.setShortcut("Ctrl+v")
        file_menu.addAction(paste_action)
        file_menu.addSeparator()
        save_action=QAction(text="Save",parent=self)
        save_action.setShortcut("Ctrl+S")
        file_menu.addAction(save_action)
        file_menu.addSeparator()
        exit_action=QAction(text="Exit",parent=self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close_window)
        file_menu.addAction(exit_action)
        
    def close_window(self):
        self.close()    
 

app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
