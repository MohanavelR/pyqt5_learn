"""
Complete PyQt5 Application - Single File Version
================================================
This is a fully working PyQt5 application that demonstrates all widgets
and features in a single file for easy testing.

To run:
1. Install PyQt5: pip install PyQt5
2. Run: python this_file.py
"""

import sys
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QGridLayout, QFormLayout, QPushButton, QLabel, QLineEdit, 
    QTextEdit, QPlainTextEdit, QComboBox, QSpinBox, QDoubleSpinBox,
    QSlider, QProgressBar, QCheckBox, QRadioButton, QListWidget,
    QTreeWidget, QTreeWidgetItem, QTableWidget, QTableWidgetItem,
    QTabWidget, QGroupBox, QScrollArea, QFrame, QDateEdit, QTimeEdit,
    QDateTimeEdit, QToolButton, QMenuBar, QMenu, QAction, QToolBar,
    QStatusBar, QMessageBox, QFileDialog, QColorDialog, QFontDialog,
    QStackedWidget, QSpacerItem, QSizePolicy, QDialog, QDialogButtonBox,
    QTableView, QHeaderView
)
from PyQt5.QtCore import (
    Qt, QDate, QTime, QDateTime, pyqtSignal, QThread, 
    QAbstractTableModel, QModelIndex, QSettings
)
from PyQt5.QtGui import QIcon, QFont, QColor


# ============================================================================
# THREADING CLASSES
# ============================================================================

class WorkerThread(QThread):
    """Background worker thread"""
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    finished = pyqtSignal()
    
    def run(self):
        """Simulate long-running task"""
        for i in range(101):
            time.sleep(0.03)
            self.progress.emit(i)
            if i % 20 == 0:
                self.status.emit(f"Processing... {i}%")
        self.status.emit("Task completed!")
        self.finished.emit()


# ============================================================================
# CUSTOM DIALOG
# ============================================================================

class CustomDialog(QDialog):
    """Custom dialog example"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Custom Dialog")
        self.setModal(True)
        self.setMinimumWidth(400)
        
        layout = QVBoxLayout()
        
        # Form
        form = QFormLayout()
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter your name...")
        form.addRow("Name:", self.name_input)
        
        self.age_input = QSpinBox()
        self.age_input.setRange(1, 120)
        form.addRow("Age:", self.age_input)
        
        layout.addLayout(form)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)
        
        self.setLayout(layout)
    
    def get_data(self):
        """Return dialog data"""
        return {
            'name': self.name_input.text(),
            'age': self.age_input.value()
        }


# ============================================================================
# MODEL-VIEW EXAMPLE
# ============================================================================

class SimpleTableModel(QAbstractTableModel):
    """Simple table model for demonstration"""
    
    def __init__(self, data=None):
        super().__init__()
        self._data = data or []
        self._headers = ["Name", "Age", "City"]
    
    def rowCount(self, parent=QModelIndex()):
        return len(self._data)
    
    def columnCount(self, parent=QModelIndex()):
        return len(self._headers) if self._data else len(self._headers)
    
    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        
        if role == Qt.DisplayRole:
            row = index.row()
            col = index.column()
            if row < len(self._data) and col < len(self._data[row]):
                return str(self._data[row][col])
        
        return None
    
    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            if section < len(self._headers):
                return self._headers[section]
        return None


# ============================================================================
# MAIN WINDOW
# ============================================================================

class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Complete PyQt5 Demo - All Widgets")
        self.setGeometry(100, 100, 1200, 800)
        
        # Apply basic styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        
        self.init_ui()
        self.create_menu_bar()
        self.create_toolbar()
        self.create_status_bar()
    
    def init_ui(self):
        """Initialize UI"""
        # Create tab widget
        self.tabs = QTabWidget()
        self.tabs.setTabPosition(QTabWidget.North)
        
        # Add tabs
        self.tabs.addTab(self.create_input_widgets(), "Input Widgets")
        self.tabs.addTab(self.create_layouts_demo(), "Layouts")
        self.tabs.addTab(self.create_selection_widgets(), "Selection")
        self.tabs.addTab(self.create_containers(), "Containers")
        self.tabs.addTab(self.create_advanced(), "Advanced")
        
        self.setCentralWidget(self.tabs)
    
    def create_input_widgets(self):
        """Create input widgets tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Text Inputs
        text_group = QGroupBox("Text Input Widgets")
        text_layout = QFormLayout()
        
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Enter text here...")
        self.line_edit.textChanged.connect(
            lambda text: self.statusBar().showMessage(f"Text: {text}", 2000)
        )
        text_layout.addRow("QLineEdit:", self.line_edit)
        
        password_edit = QLineEdit()
        password_edit.setEchoMode(QLineEdit.Password)
        text_layout.addRow("Password:", password_edit)
        
        text_group.setLayout(text_layout)
        layout.addWidget(text_group)
        
        # Buttons
        button_group = QGroupBox("Buttons")
        button_layout = QVBoxLayout()
        
        push_btn = QPushButton("Click Me!")
        push_btn.clicked.connect(self.on_button_clicked)
        button_layout.addWidget(push_btn)
        
        self.checkbox = QCheckBox("Check me")
        self.checkbox.stateChanged.connect(
            lambda state: print(f"Checkbox: {'Checked' if state else 'Unchecked'}")
        )
        button_layout.addWidget(self.checkbox)
        
        radio1 = QRadioButton("Option 1")
        radio2 = QRadioButton("Option 2")
        radio1.setChecked(True)
        button_layout.addWidget(radio1)
        button_layout.addWidget(radio2)
        
        button_group.setLayout(button_layout)
        layout.addWidget(button_group)
        
        # Value Widgets
        value_group = QGroupBox("Value Input Widgets")
        value_layout = QFormLayout()
        
        self.spinbox = QSpinBox()
        self.spinbox.setRange(0, 100)
        self.spinbox.setValue(50)
        self.spinbox.valueChanged.connect(self.on_spinbox_changed)
        value_layout.addRow("QSpinBox:", self.spinbox)
        
        double_spin = QDoubleSpinBox()
        double_spin.setRange(0.0, 10.0)
        double_spin.setValue(5.0)
        double_spin.setDecimals(2)
        value_layout.addRow("QDoubleSpinBox:", double_spin)
        
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(50)
        self.slider.valueChanged.connect(self.on_slider_changed)
        value_layout.addRow("QSlider:", self.slider)
        
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(50)
        value_layout.addRow("QProgressBar:", self.progress)
        
        value_group.setLayout(value_layout)
        layout.addWidget(value_group)
        
        # Date & Time
        datetime_group = QGroupBox("Date & Time Widgets")
        datetime_layout = QFormLayout()
        
        date_edit = QDateEdit()
        date_edit.setDate(QDate.currentDate())
        date_edit.setCalendarPopup(True)
        datetime_layout.addRow("QDateEdit:", date_edit)
        
        time_edit = QTimeEdit()
        time_edit.setTime(QTime.currentTime())
        datetime_layout.addRow("QTimeEdit:", time_edit)
        
        datetime_edit = QDateTimeEdit()
        datetime_edit.setDateTime(QDateTime.currentDateTime())
        datetime_layout.addRow("QDateTimeEdit:", datetime_edit)
        
        datetime_group.setLayout(datetime_layout)
        layout.addWidget(datetime_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_layouts_demo(self):
        """Create layouts demonstration tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # VBox Layout
        vbox_group = QGroupBox("QVBoxLayout - Vertical")
        vbox = QVBoxLayout()
        vbox.addWidget(QLabel("Item 1"))
        vbox.addWidget(QLabel("Item 2"))
        vbox.addWidget(QLabel("Item 3"))
        vbox_group.setLayout(vbox)
        layout.addWidget(vbox_group)
        
        # HBox Layout
        hbox_group = QGroupBox("QHBoxLayout - Horizontal")
        hbox = QHBoxLayout()
        hbox.addWidget(QPushButton("Button 1"))
        hbox.addWidget(QPushButton("Button 2"))
        hbox.addWidget(QPushButton("Button 3"))
        hbox_group.setLayout(hbox)
        layout.addWidget(hbox_group)
        
        # Grid Layout
        grid_group = QGroupBox("QGridLayout - Grid")
        grid = QGridLayout()
        for i in range(3):
            for j in range(3):
                grid.addWidget(QPushButton(f"{i},{j}"), i, j)
        grid_group.setLayout(grid)
        layout.addWidget(grid_group)
        
        # Form Layout
        form_group = QGroupBox("QFormLayout - Forms")
        form = QFormLayout()
        form.addRow("Name:", QLineEdit())
        form.addRow("Email:", QLineEdit())
        form.addRow("Age:", QSpinBox())
        form_group.setLayout(form)
        layout.addWidget(form_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_selection_widgets(self):
        """Create selection widgets tab"""
        widget = QWidget()
        layout = QHBoxLayout()
        
        # ComboBox
        combo_group = QGroupBox("QComboBox")
        combo_layout = QVBoxLayout()
        self.combo = QComboBox()
        self.combo.addItems(["Option 1", "Option 2", "Option 3", "Option 4"])
        self.combo.currentTextChanged.connect(
            lambda text: print(f"Combo: {text}")
        )
        combo_layout.addWidget(self.combo)
        combo_group.setLayout(combo_layout)
        layout.addWidget(combo_group)
        
        # ListWidget
        list_group = QGroupBox("QListWidget")
        list_layout = QVBoxLayout()
        self.list_widget = QListWidget()
        self.list_widget.addItems([f"Item {i+1}" for i in range(10)])
        list_layout.addWidget(self.list_widget)
        list_group.setLayout(list_layout)
        layout.addWidget(list_group)
        
        # TreeWidget
        tree_group = QGroupBox("QTreeWidget")
        tree_layout = QVBoxLayout()
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Name", "Value"])
        
        root1 = QTreeWidgetItem(self.tree, ["Parent 1", ""])
        child1 = QTreeWidgetItem(root1, ["Child 1.1", "10"])
        child2 = QTreeWidgetItem(root1, ["Child 1.2", "20"])
        
        root2 = QTreeWidgetItem(self.tree, ["Parent 2", ""])
        child3 = QTreeWidgetItem(root2, ["Child 2.1", "30"])
        
        self.tree.expandAll()
        tree_layout.addWidget(self.tree)
        tree_group.setLayout(tree_layout)
        layout.addWidget(tree_group)
        
        # TableWidget
        table_group = QGroupBox("QTableWidget")
        table_layout = QVBoxLayout()
        self.table = QTableWidget()
        self.table.setRowCount(5)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Name", "Age", "City"])
        
        data = [
            ["Alice", "25", "New York"],
            ["Bob", "30", "London"],
            ["Charlie", "35", "Paris"],
        ]
        for row, row_data in enumerate(data):
            for col, value in enumerate(row_data):
                self.table.setItem(row, col, QTableWidgetItem(value))
        
        self.table.resizeColumnsToContents()
        table_layout.addWidget(self.table)
        table_group.setLayout(table_layout)
        layout.addWidget(table_group)
        
        widget.setLayout(layout)
        return widget
    
    def create_containers(self):
        """Create container widgets tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # GroupBox
        group = QGroupBox("QGroupBox Example")
        group.setCheckable(True)
        group_layout = QVBoxLayout()
        group_layout.addWidget(QLabel("Content inside group box"))
        group_layout.addWidget(QPushButton("Button"))
        group.setLayout(group_layout)
        layout.addWidget(group)
        
        # ScrollArea
        scroll_group = QGroupBox("QScrollArea")
        scroll_layout = QVBoxLayout()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setMaximumHeight(150)
        
        scroll_content = QWidget()
        scroll_content_layout = QVBoxLayout()
        for i in range(20):
            scroll_content_layout.addWidget(QLabel(f"Item {i+1}"))
        scroll_content.setLayout(scroll_content_layout)
        scroll.setWidget(scroll_content)
        
        scroll_layout.addWidget(scroll)
        scroll_group.setLayout(scroll_layout)
        layout.addWidget(scroll_group)
        
        # StackedWidget
        stack_group = QGroupBox("QStackedWidget")
        stack_layout = QVBoxLayout()
        
        self.stacked = QStackedWidget()
        
        page1 = QLabel("Page 1 Content")
        page2 = QLabel("Page 2 Content")
        page3 = QLabel("Page 3 Content")
        
        self.stacked.addWidget(page1)
        self.stacked.addWidget(page2)
        self.stacked.addWidget(page3)
        
        stack_layout.addWidget(self.stacked)
        
        btn_layout = QHBoxLayout()
        btn1 = QPushButton("Page 1")
        btn1.clicked.connect(lambda: self.stacked.setCurrentIndex(0))
        btn2 = QPushButton("Page 2")
        btn2.clicked.connect(lambda: self.stacked.setCurrentIndex(1))
        btn3 = QPushButton("Page 3")
        btn3.clicked.connect(lambda: self.stacked.setCurrentIndex(2))
        btn_layout.addWidget(btn1)
        btn_layout.addWidget(btn2)
        btn_layout.addWidget(btn3)
        stack_layout.addLayout(btn_layout)
        
        stack_group.setLayout(stack_layout)
        layout.addWidget(stack_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_advanced(self):
        """Create advanced features tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # Dialogs
        dialog_group = QGroupBox("Dialogs")
        dialog_layout = QHBoxLayout()
        
        info_btn = QPushButton("Info Dialog")
        info_btn.clicked.connect(self.show_info)
        dialog_layout.addWidget(info_btn)
        
        warning_btn = QPushButton("Warning")
        warning_btn.clicked.connect(self.show_warning)
        dialog_layout.addWidget(warning_btn)
        
        question_btn = QPushButton("Question")
        question_btn.clicked.connect(self.show_question)
        dialog_layout.addWidget(question_btn)
        
        file_btn = QPushButton("Open File")
        file_btn.clicked.connect(self.show_file_dialog)
        dialog_layout.addWidget(file_btn)
        
        color_btn = QPushButton("Color Picker")
        color_btn.clicked.connect(self.show_color_dialog)
        dialog_layout.addWidget(color_btn)
        
        custom_btn = QPushButton("Custom Dialog")
        custom_btn.clicked.connect(self.show_custom_dialog)
        dialog_layout.addWidget(custom_btn)
        
        dialog_group.setLayout(dialog_layout)
        layout.addWidget(dialog_group)
        
        # Threading
        thread_group = QGroupBox("Threading - Background Tasks")
        thread_layout = QVBoxLayout()
        
        self.thread_progress = QProgressBar()
        self.thread_progress.setRange(0, 100)
        thread_layout.addWidget(self.thread_progress)
        
        thread_btn = QPushButton("Start Background Task")
        thread_btn.clicked.connect(self.start_thread)
        thread_layout.addWidget(thread_btn)
        
        self.thread_label = QLabel("Status: Ready")
        thread_layout.addWidget(self.thread_label)
        
        thread_group.setLayout(thread_layout)
        layout.addWidget(thread_group)
        
        # Model-View
        model_group = QGroupBox("Model-View Architecture")
        model_layout = QVBoxLayout()
        
        sample_data = [
            ["Alice", 28, "New York"],
            ["Bob", 35, "London"],
            ["Charlie", 22, "Paris"],
        ]
        
        model = SimpleTableModel(sample_data)
        view = QTableView()
        view.setModel(model)
        view.horizontalHeader().setStretchLastSection(True)
        
        model_layout.addWidget(view)
        model_group.setLayout(model_layout)
        layout.addWidget(model_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        new_action = QAction("&New", self)
        new_action.setShortcut("Ctrl+N")
        new_action.triggered.connect(lambda: self.statusBar().showMessage("New file", 2000))
        file_menu.addAction(new_action)
        
        open_action = QAction("&Open", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.show_file_dialog)
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit menu
        edit_menu = menubar.addMenu("&Edit")
        edit_menu.addAction("&Copy")
        edit_menu.addAction("&Paste")
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_toolbar(self):
        """Create toolbar"""
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)
        
        new_action = QAction("New", self)
        new_action.triggered.connect(lambda: self.statusBar().showMessage("New", 2000))
        toolbar.addAction(new_action)
        
        toolbar.addSeparator()
        
        save_action = QAction("Save", self)
        toolbar.addAction(save_action)
        
        toolbar.addWidget(QLabel("  Search: "))
        search_box = QLineEdit()
        search_box.setMaximumWidth(200)
        toolbar.addWidget(search_box)
    
    def create_status_bar(self):
        """Create status bar"""
        statusbar = self.statusBar()
        statusbar.showMessage("Ready", 3000)
    
    # Signal Handlers
    def on_button_clicked(self):
        QMessageBox.information(self, "Info", "Button was clicked!")
    
    def on_spinbox_changed(self, value):
        self.progress.setValue(value)
        self.slider.setValue(value)
    
    def on_slider_changed(self, value):
        self.spinbox.setValue(value)
        self.progress.setValue(value)
    
    def show_info(self):
        QMessageBox.information(self, "Information", "This is an info dialog")
    
    def show_warning(self):
        QMessageBox.warning(self, "Warning", "This is a warning dialog!")
    
    def show_question(self):
        reply = QMessageBox.question(
            self, "Question", "Do you want to proceed?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.statusBar().showMessage("User clicked Yes", 2000)
    
    def show_file_dialog(self):
        filename, _ = QFileDialog.getOpenFileName(
            self, "Open File", "", "All Files (*)"
        )
        if filename:
            self.statusBar().showMessage(f"Selected: {filename}", 3000)
    
    def show_color_dialog(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.statusBar().showMessage(f"Color: {color.name()}", 2000)
    
    def show_custom_dialog(self):
        dialog = CustomDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            self.statusBar().showMessage(f"Name: {data['name']}, Age: {data['age']}", 3000)
    
    def show_about(self):
        QMessageBox.about(
            self, "About",
            "<h2>PyQt5 Complete Demo</h2>"
            "<p>Version 1.0</p>"
            "<p>Demonstrates all PyQt5 widgets and features.</p>"
        )
    
    def start_thread(self):
        """Start background thread"""
        self.thread = WorkerThread()
        self.thread.progress.connect(self.thread_progress.setValue)
        self.thread.status.connect(self.thread_label.setText)
        self.thread.finished.connect(self.thread_finished)
        self.thread.start()
        self.thread_label.setText("Status: Running...")
    
    def thread_finished(self):
        """Handle thread completion"""
        self.thread_label.setText("Status: Completed!")
        QMessageBox.information(self, "Done", "Background task completed!")


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def main():
    """Main application entry point"""
    
    # High DPI support (must be set before QApplication)
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # Create application
    app = QApplication(sys.argv)
    
    # Set application info
    app.setApplicationName("PyQt5 Complete Demo")
    app.setOrganizationName("MyCompany")
    
    # Set style
    app.setStyle('Fusion')
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    # Start event loop
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()


"""
INSTRUCTIONS:
=============

1. Save this file as 'pyqt5_demo.py'

2. Install PyQt5:
   pip install PyQt5

3. Run the application:
   python pyqt5_demo.py

4. Explore all tabs:
   - Input Widgets: All text inputs, buttons, values
   - Layouts: VBox, HBox, Grid, Form layouts
   - Selection: ComboBox, List, Tree, Table widgets
   - Containers: GroupBox, ScrollArea, StackedWidget
   - Advanced: Dialogs, Threading, Model-View

FEATURES DEMONSTRATED:
======================
✅ All input widgets (QLineEdit, buttons, checkboxes, etc.)
✅ All layouts (VBox, HBox, Grid, Form)
✅ Selection widgets (ComboBox, List, Tree, Table)
✅ Container widgets (GroupBox, ScrollArea, Stacked)
✅ Date/Time widgets
✅ Menu bar and toolbar
✅ Status bar
✅ All dialog types (Info, Warning, Question, File, Color)
✅ Custom dialogs
✅ Threading (QThread)
✅ Model-View architecture (QAbstractTableModel)
✅ Signals and slots
✅ Styling (inline QSS)

COMMON ISSUES:
==============
If you get "No module named 'PyQt5'":
  → Run: pip install PyQt5

If the app doesn't appear:
  → Check that you're calling window.show()
  → Check sys.exit(app.exec_())

If threading doesn't work:
  → Make sure you store thread reference (self.thread)
  → Use signals for UI updates, never direct UI access
"""