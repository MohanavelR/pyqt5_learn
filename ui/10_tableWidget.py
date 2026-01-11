from PyQt5.QtWidgets import (QApplication, 
QDialog, QWidget, QMainWindow,QSpinBox,
QHBoxLayout,QVBoxLayout,QLabel,QTableWidget,QTableWidgetItem,
)
from PyQt5.QtGui import QIcon
import sys






class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("")
        self.setGeometry(200, 200, 400, 300)
        self.create_table()
        self.show()
    def create_table(self):
        vbox=QVBoxLayout()
        users = [
    {"name": "Mohan", "age": 23, "phone": "9876543210"},
    {"name": "Arun",  "age": 25, "phone": "9123456780"},
    {"name": "Kumar", "age": 28, "phone": "9001122334"}
]
        table_widget=QTableWidget()
        table_widget.setRowCount(len(users)+1)
        table_widget.setColumnCount(3)
        table_widget.setSortingEnabled(True)
        table_widget.setItem(0,0,QTableWidgetItem("Name"))
        table_widget.setItem(0,1,QTableWidgetItem("Age"))
        table_widget.setItem(0,2,QTableWidgetItem("Phone"))

        for row,user in enumerate(users):
           table_widget.setItem(row+1,0,QTableWidgetItem(user["name"]))
           table_widget.setItem(row+1,1,QTableWidgetItem(str(user["age"])))
           table_widget.setItem(row+1,2,QTableWidgetItem(user["phone"]))
       
  
        vbox.addWidget(table_widget)
        self.setLayout(vbox)


app = QApplication(sys.argv)
window = Window()
sys.exit(app.exec_())
'''
headers = list(users[0].keys())

table_widget.setColumnCount(len(headers))
table_widget.setRowCount(len(users))
table_widget.setHorizontalHeaderLabels(headers)

for row, user in enumerate(users):
    for col, key in enumerate(headers):
        table_widget.setItem(row, col, QTableWidgetItem(str(user[key])))

'''