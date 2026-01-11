"""
Main Window - Complete PyQt5 UI Implementation
==============================================
This file demonstrates ALL PyQt5 widgets, layouts, and features in a single application.
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit, QPlainTextEdit, QComboBox,
    QSpinBox, QDoubleSpinBox, QSlider, QProgressBar, QCheckBox, QRadioButton,
    QListWidget, QTreeWidget, QTreeWidgetItem, QTableWidget, QTableWidgetItem,
    QTabWidget, QGroupBox, QScrollArea, QFrame, QDateEdit, QTimeEdit, QDateTimeEdit,
    QToolButton, QMenuBar, QMenu, QAction, QToolBar, QStatusBar, QMessageBox,
    QFileDialog, QColorDialog, QFontDialog, QStackedWidget, QMdiArea, QMdiSubWindow,
    QSpacerItem, QSizePolicy, QDialogButtonBox, QDialog
)
from PyQt5.QtCore import Qt, QDate, QTime, QDateTime, pyqtSignal, QThread
from PyQt5.QtGui import QIcon, QFont, QColor, QPalette
from ui.dialogs import CustomDialog
from utils.threads import WorkerThread
import datetime


class MainWindow(QMainWindow):
    """
    QMainWindow - The Main Application Window
    =========================================
    
    QMainWindow provides:
    - Menu bar (top)
    - Toolbars (top/bottom/left/right)
    - Status bar (bottom)
    - Central widget (main area)
    - Dock widgets (floating panels)
    
    It's the standard container for full-featured applications.
    
    Key Methods:
    - setCentralWidget(widget): Sets the main widget
    - menuBar(): Returns the menu bar
    - addToolBar(toolbar): Adds a toolbar
    - statusBar(): Returns the status bar
    """
    
    def __init__(self):
        super().__init__()
        
        # Window properties
        self.setWindowTitle("Complete PyQt5 Demo - All Widgets & Features")
        
        # setGeometry(x, y, width, height)
        # x, y: Position on screen (pixels from top-left)
        # width, height: Window size
        self.setGeometry(100, 100, 1400, 900)
        
        # Alternative: setMinimumSize() - prevents resizing below this
        # self.setMinimumSize(800, 600)
        
        # Initialize UI components
        self.init_ui()
        self.create_menu_bar()
        self.create_toolbar()
        self.create_status_bar()
        
    def init_ui(self):
        """Initialize the central widget with tabs for different sections"""
        
        # QTabWidget - Tabbed container for organizing multiple pages
        # Parameters:
        # - setTabPosition(): North (top), South (bottom), East, West
        # - setTabShape(): Rounded, Triangular
        # - setMovable(True): Allows dragging tabs to reorder
        self.tabs = QTabWidget()
        self.tabs.setTabPosition(QTabWidget.North)
        self.tabs.setMovable(True)
        
        # Add tabs for different widget categories
        self.tabs.addTab(self.create_layout_demo(), "Layouts")
        self.tabs.addTab(self.create_input_widgets(), "Input Widgets")
        self.tabs.addTab(self.create_display_widgets(), "Display Widgets")
        self.tabs.addTab(self.create_selection_widgets(), "Selection Widgets")
        self.tabs.addTab(self.create_container_widgets(), "Containers")
        self.tabs.addTab(self.create_advanced_widgets(), "Advanced")
        
        # Set as central widget
        # Only ONE widget can be the central widget
        # Use layouts to combine multiple widgets
        self.setCentralWidget(self.tabs)
    
    def create_layout_demo(self):
        """
        LAYOUTS - Complete Guide
        ========================
        Layouts automatically position and size widgets.
        They handle window resizing and maintain proportions.
        
        Types:
        1. QVBoxLayout: Vertical stacking
        2. QHBoxLayout: Horizontal stacking
        3. QGridLayout: Grid positioning (rows & columns)
        4. QFormLayout: Label-field pairs (forms)
        5. QStackedLayout: One widget visible at a time
        """
        
        widget = QWidget()
        main_layout = QVBoxLayout()
        
        # Section 1: QVBoxLayout Demo
        # ---------------------------
        vbox_group = QGroupBox("QVBoxLayout - Vertical Stacking")
        vbox = QVBoxLayout()
        
        # setSpacing(pixels): Gap between widgets
        vbox.setSpacing(10)
        
        # setContentsMargins(left, top, right, bottom): Inner padding
        vbox.setContentsMargins(15, 15, 15, 15)
        
        vbox.addWidget(QLabel("Item 1 (top)"))
        vbox.addWidget(QLabel("Item 2"))
        vbox.addWidget(QLabel("Item 3 (bottom)"))
        
        # addStretch(factor): Adds expandable space
        # Higher factor = takes more space
        vbox.addStretch(1)
        
        vbox_group.setLayout(vbox)
        main_layout.addWidget(vbox_group)
        
        # Section 2: QHBoxLayout Demo
        # ---------------------------
        hbox_group = QGroupBox("QHBoxLayout - Horizontal Stacking")
        hbox = QHBoxLayout()
        hbox.setSpacing(10)
        
        hbox.addWidget(QPushButton("Button 1"))
        hbox.addWidget(QPushButton("Button 2"))
        hbox.addWidget(QPushButton("Button 3"))
        
        # QSpacerItem: Fixed or expanding space
        # Parameters: width, height, horizontal_policy, vertical_policy
        spacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)
        hbox.addItem(spacer)
        
        hbox.addWidget(QPushButton("Button 4 (right)"))
        
        hbox_group.setLayout(hbox)
        main_layout.addWidget(hbox_group)
        
        # Section 3: QGridLayout Demo
        # ---------------------------
        grid_group = QGroupBox("QGridLayout - Grid Positioning")
        grid = QGridLayout()
        
        # addWidget(widget, row, column, rowSpan, columnSpan)
        # Rows and columns are 0-indexed
        grid.addWidget(QLabel("Name:"), 0, 0)
        grid.addWidget(QLineEdit(), 0, 1, 1, 2)  # Spans 2 columns
        
        grid.addWidget(QLabel("Email:"), 1, 0)
        grid.addWidget(QLineEdit(), 1, 1, 1, 2)
        
        grid.addWidget(QLabel("Message:"), 2, 0)
        grid.addWidget(QTextEdit(), 2, 1, 2, 2)  # Spans 2 rows, 2 columns
        
        # setRowStretch(row, factor): Makes row expandable
        grid.setRowStretch(3, 1)
        
        # setColumnStretch(column, factor): Makes column expandable
        grid.setColumnStretch(2, 1)
        
        grid_group.setLayout(grid)
        main_layout.addWidget(grid_group)
        
        # Section 4: QFormLayout Demo
        # ---------------------------
        form_group = QGroupBox("QFormLayout - Forms")
        form = QFormLayout()
        
        # addRow(label, field): Creates label-field pairs
        form.addRow("Username:", QLineEdit())
        form.addRow("Password:", QLineEdit())
        form.addRow("Remember:", QCheckBox())
        
        # setLabelAlignment(): Align labels (Left, Right, Center)
        form.setLabelAlignment(Qt.AlignRight)
        
        # setFieldGrowthPolicy(): How fields grow
        # AllNonFixedFieldsGrow, ExpandingFieldsGrow, FieldsStayAtSizeHint
        form.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
        
        form_group.setLayout(form)
        main_layout.addWidget(form_group)
        
        # Section 5: Nested Layouts
        # -------------------------
        nested_group = QGroupBox("Nested Layouts")
        nested_main = QVBoxLayout()
        
        # Top row: horizontal layout
        top_row = QHBoxLayout()
        top_row.addWidget(QPushButton("A"))
        top_row.addWidget(QPushButton("B"))
        nested_main.addLayout(top_row)
        
        # Bottom row: grid layout
        bottom_grid = QGridLayout()
        for i in range(2):
            for j in range(3):
                bottom_grid.addWidget(QPushButton(f"{i},{j}"), i, j)
        nested_main.addLayout(bottom_grid)
        
        nested_group.setLayout(nested_main)
        main_layout.addWidget(nested_group)
        
        widget.setLayout(main_layout)
        return widget
    
    def create_input_widgets(self):
        """
        INPUT WIDGETS - Complete Collection
        ===================================
        These widgets accept user input.
        """
        
        widget = QWidget()
        layout = QVBoxLayout()
        
        # QLineEdit - Single-line text input
        # ----------------------------------
        line_group = QGroupBox("QLineEdit - Single Line Text")
        line_layout = QFormLayout()
        
        # Basic line edit
        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText("Enter text here...")  # Hint text
        self.line_edit.setMaxLength(50)  # Maximum characters
        self.line_edit.textChanged.connect(self.on_text_changed)  # Signal
        line_layout.addRow("Basic:", self.line_edit)
        
        # Password input
        password_edit = QLineEdit()
        password_edit.setEchoMode(QLineEdit.Password)  # Hides text with dots
        # Echo modes: Normal, NoEcho, Password, PasswordEchoOnEdit
        line_layout.addRow("Password:", password_edit)
        
        # Read-only
        readonly_edit = QLineEdit("Read-only text")
        readonly_edit.setReadOnly(True)
        line_layout.addRow("Read-only:", readonly_edit)
        
        line_group.setLayout(line_layout)
        layout.addWidget(line_group)
        
        # QTextEdit & QPlainTextEdit - Multi-line text
        # --------------------------------------------
        text_group = QGroupBox("QTextEdit & QPlainTextEdit")
        text_layout = QHBoxLayout()
        
        # QTextEdit: Rich text (HTML, formatting)
        self.text_edit = QTextEdit()
        self.text_edit.setPlaceholderText("Rich text editor...")
        self.text_edit.setMaximumHeight(100)
        text_layout.addWidget(self.text_edit)
        
        # QPlainTextEdit: Plain text (faster for large documents)
        self.plain_text = QPlainTextEdit()
        self.plain_text.setPlaceholderText("Plain text editor...")
        self.plain_text.setMaximumHeight(100)
        text_layout.addWidget(self.plain_text)
        
        text_group.setLayout(text_layout)
        layout.addWidget(text_group)
        
        # Buttons - All Types
        # -------------------
        button_group = QGroupBox("Buttons")
        button_layout = QVBoxLayout()
        
        # QPushButton: Standard clickable button
        push_btn = QPushButton("QPushButton - Click Me!")
        push_btn.clicked.connect(self.on_button_clicked)
        push_btn.setToolTip("This is a tooltip")  # Hover text
        button_layout.addWidget(push_btn)
        
        # QToolButton: Compact button (often with icon)
        tool_btn = QToolButton()
        tool_btn.setText("QToolButton")
        tool_btn.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
        button_layout.addWidget(tool_btn)
        
        # QCheckBox: Toggle on/off
        self.checkbox = QCheckBox("QCheckBox - Check me")
        self.checkbox.setTristate(True)  # Allows 3 states: unchecked, checked, partial
        self.checkbox.stateChanged.connect(self.on_checkbox_changed)
        button_layout.addWidget(self.checkbox)
        
        # QRadioButton: One selection from group
        radio1 = QRadioButton("Option 1")
        radio2 = QRadioButton("Option 2")
        radio3 = QRadioButton("Option 3")
        radio1.setChecked(True)  # Default selection
        button_layout.addWidget(radio1)
        button_layout.addWidget(radio2)
        button_layout.addWidget(radio3)
        
        button_group.setLayout(button_layout)
        layout.addWidget(button_group)
        
        # Value Widgets
        # -------------
        value_group = QGroupBox("Value Input Widgets")
        value_layout = QFormLayout()
        
        # QSpinBox: Integer input
        self.spinbox = QSpinBox()
        self.spinbox.setRange(0, 100)  # Min and max
        self.spinbox.setValue(50)      # Default value
        self.spinbox.setSuffix(" units")  # Text after value
        self.spinbox.valueChanged.connect(self.on_spinbox_changed)
        value_layout.addRow("QSpinBox:", self.spinbox)
        
        # QDoubleSpinBox: Float input
        double_spin = QDoubleSpinBox()
        double_spin.setRange(0.0, 10.0)
        double_spin.setValue(5.5)
        double_spin.setDecimals(2)  # Decimal places
        double_spin.setSingleStep(0.1)  # Increment per step
        double_spin.setPrefix("$")  # Text before value
        value_layout.addRow("QDoubleSpinBox:", double_spin)
        
        # QSlider: Visual slider
        self.slider = QSlider(Qt.Horizontal)
        self.slider.setRange(0, 100)
        self.slider.setValue(50)
        self.slider.setTickPosition(QSlider.TicksBelow)
        self.slider.setTickInterval(10)
        self.slider.valueChanged.connect(self.on_slider_changed)
        value_layout.addRow("QSlider:", self.slider)
        
        # QProgressBar: Progress indicator
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(50)
        # self.progress.setTextVisible(False)  # Hide percentage
        value_layout.addRow("QProgressBar:", self.progress)
        
        value_group.setLayout(value_layout)
        layout.addWidget(value_group)
        
        # Date & Time Widgets
        # -------------------
        datetime_group = QGroupBox("Date & Time Widgets")
        datetime_layout = QFormLayout()
        
        # QDateEdit: Date picker
        date_edit = QDateEdit()
        date_edit.setDate(QDate.currentDate())
        date_edit.setCalendarPopup(True)  # Shows calendar dropdown
        date_edit.setDisplayFormat("dd/MM/yyyy")
        datetime_layout.addRow("QDateEdit:", date_edit)
        
        # QTimeEdit: Time picker
        time_edit = QTimeEdit()
        time_edit.setTime(QTime.currentTime())
        time_edit.setDisplayFormat("HH:mm:ss")
        datetime_layout.addRow("QTimeEdit:", time_edit)
        
        # QDateTimeEdit: Combined date & time
        datetime_edit = QDateTimeEdit()
        datetime_edit.setDateTime(QDateTime.currentDateTime())
        datetime_edit.setCalendarPopup(True)
        datetime_layout.addRow("QDateTimeEdit:", datetime_edit)
        
        datetime_group.setLayout(datetime_layout)
        layout.addWidget(datetime_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_display_widgets(self):
        """Display-only widgets"""
        
        widget = QWidget()
        layout = QVBoxLayout()
        
        # QLabel - Text and image display
        # --------------------------------
        label_group = QGroupBox("QLabel - Text & Images")
        label_layout = QVBoxLayout()
        
        # Text label
        text_label = QLabel("This is a QLabel with text")
        text_label.setAlignment(Qt.AlignCenter)
        # Alignment: AlignLeft, AlignRight, AlignCenter, AlignJustify
        label_layout.addWidget(text_label)
        
        # Styled label
        styled_label = QLabel("Styled Label")
        styled_label.setStyleSheet("""
            QLabel {
                background-color: #3498db;
                color: white;
                padding: 10px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        label_layout.addWidget(styled_label)
        
        # Rich text (HTML)
        html_label = QLabel("<b>Bold</b>, <i>Italic</i>, <u>Underline</u>")
        html_label.setTextFormat(Qt.RichText)
        label_layout.addWidget(html_label)
        
        # Selectable text
        selectable_label = QLabel("You can select this text")
        selectable_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        label_layout.addWidget(selectable_label)
        
        label_group.setLayout(label_layout)
        layout.addWidget(label_group)
        
        # QFrame - Visual separator
        # -------------------------
        frame_group = QGroupBox("QFrame - Separators & Containers")
        frame_layout = QVBoxLayout()
        
        frame_layout.addWidget(QLabel("Content above line"))
        
        # Horizontal line
        h_line = QFrame()
        h_line.setFrameShape(QFrame.HLine)
        h_line.setFrameShadow(QFrame.Sunken)
        # Shapes: HLine, VLine, Box, Panel, StyledPanel
        # Shadows: Plain, Raised, Sunken
        frame_layout.addWidget(h_line)
        
        frame_layout.addWidget(QLabel("Content below line"))
        
        frame_group.setLayout(frame_layout)
        layout.addWidget(frame_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_selection_widgets(self):
        """Selection and list widgets"""
        
        widget = QWidget()
        layout = QHBoxLayout()
        
        # QComboBox - Dropdown list
        # -------------------------
        combo_group = QGroupBox("QComboBox")
        combo_layout = QVBoxLayout()
        
        self.combo = QComboBox()
        self.combo.addItem("Option 1")
        self.combo.addItem("Option 2")
        self.combo.addItems(["Option 3", "Option 4", "Option 5"])
        self.combo.setEditable(True)  # Allows typing custom values
        self.combo.currentIndexChanged.connect(self.on_combo_changed)
        self.combo.currentTextChanged.connect(self.on_combo_text_changed)
        combo_layout.addWidget(self.combo)
        
        combo_group.setLayout(combo_layout)
        layout.addWidget(combo_group)
        
        # QListWidget - List of items
        # ---------------------------
        list_group = QGroupBox("QListWidget")
        list_layout = QVBoxLayout()
        
        self.list_widget = QListWidget()
        self.list_widget.addItem("List Item 1")
        self.list_widget.addItems(["Item 2", "Item 3", "Item 4"])
        self.list_widget.setSelectionMode(QListWidget.MultiSelection)
        # Selection modes: SingleSelection, MultiSelection, ExtendedSelection
        self.list_widget.itemClicked.connect(self.on_list_item_clicked)
        list_layout.addWidget(self.list_widget)
        
        list_group.setLayout(list_layout)
        layout.addWidget(list_group)
        
        # QTreeWidget - Hierarchical tree
        # -------------------------------
        tree_group = QGroupBox("QTreeWidget")
        tree_layout = QVBoxLayout()
        
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Name", "Value"])
        
        # Add root items
        root1 = QTreeWidgetItem(self.tree, ["Parent 1", ""])
        root2 = QTreeWidgetItem(self.tree, ["Parent 2", ""])
        
        # Add children
        child1 = QTreeWidgetItem(root1, ["Child 1.1", "10"])
        child2 = QTreeWidgetItem(root1, ["Child 1.2", "20"])
        child3 = QTreeWidgetItem(root2, ["Child 2.1", "30"])
        
        self.tree.expandAll()
        tree_layout.addWidget(self.tree)
        
        tree_group.setLayout(tree_layout)
        layout.addWidget(tree_group)
        
        # QTableWidget - Table/grid
        # -------------------------
        table_group = QGroupBox("QTableWidget")
        table_layout = QVBoxLayout()
        
        self.table = QTableWidget()
        self.table.setRowCount(5)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Name", "Age", "City"])
        
        # Populate table
        data = [
            ["Alice", "25", "New York"],
            ["Bob", "30", "London"],
            ["Charlie", "35", "Paris"],
        ]
        for row, row_data in enumerate(data):
            for col, value in enumerate(row_data):
                self.table.setItem(row, col, QTableWidgetItem(value))
        
        # Resize columns to content
        self.table.resizeColumnsToContents()
        table_layout.addWidget(self.table)
        
        table_group.setLayout(table_layout)
        layout.addWidget(table_group)
        
        widget.setLayout(layout)
        return widget
    
    def create_container_widgets(self):
        """Container widgets"""
        
        widget = QWidget()
        layout = QVBoxLayout()
        
        # QGroupBox - Titled container
        # ----------------------------
        group1 = QGroupBox("QGroupBox Title")
        group1.setCheckable(True)  # Makes title a checkbox
        group1.setChecked(True)
        group_layout = QVBoxLayout()
        group_layout.addWidget(QLabel("Content inside group box"))
        group_layout.addWidget(QPushButton("Button"))
        group1.setLayout(group_layout)
        layout.addWidget(group1)
        
        # QScrollArea - Scrollable container
        # ----------------------------------
        scroll_group = QGroupBox("QScrollArea")
        scroll_layout = QVBoxLayout()
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)  # Important: allows content to resize
        scroll.setMaximumHeight(150)
        
        scroll_content = QWidget()
        scroll_content_layout = QVBoxLayout()
        for i in range(20):
            scroll_content_layout.addWidget(QLabel(f"Scrollable Item {i+1}"))
        scroll_content.setLayout(scroll_content_layout)
        
        scroll.setWidget(scroll_content)
        scroll_layout.addWidget(scroll)
        scroll_group.setLayout(scroll_layout)
        layout.addWidget(scroll_group)
        
        # QTabWidget - Already shown in main UI
        # QStackedWidget - Shown in advanced section
        
        widget.setLayout(layout)
        return widget
    
    def create_advanced_widgets(self):
        """Advanced widgets and features"""
        
        widget = QWidget()
        layout = QVBoxLayout()
        
        # QStackedWidget - Multiple pages, one visible
        # --------------------------------------------
        stack_group = QGroupBox("QStackedWidget - Page Switcher")
        stack_layout = QVBoxLayout()
        
        self.stacked = QStackedWidget()
        
        # Page 1
        page1 = QWidget()
        page1_layout = QVBoxLayout()
        page1_layout.addWidget(QLabel("This is Page 1"))
        page1.setLayout(page1_layout)
        
        # Page 2
        page2 = QWidget()
        page2_layout = QVBoxLayout()
        page2_layout.addWidget(QLabel("This is Page 2"))
        page2.setLayout(page2_layout)
        
        # Page 3
        page3 = QWidget()
        page3_layout = QVBoxLayout()
        page3_layout.addWidget(QLabel("This is Page 3"))
        page3.setLayout(page3_layout)
        
        self.stacked.addWidget(page1)
        self.stacked.addWidget(page2)
        self.stacked.addWidget(page3)
        
        stack_layout.addWidget(self.stacked)
        
        # Buttons to switch pages
        button_row = QHBoxLayout()
        btn1 = QPushButton("Page 1")
        btn1.clicked.connect(lambda: self.stacked.setCurrentIndex(0))
        btn2 = QPushButton("Page 2")
        btn2.clicked.connect(lambda: self.stacked.setCurrentIndex(1))
        btn3 = QPushButton("Page 3")
        btn3.clicked.connect(lambda: self.stacked.setCurrentIndex(2))
        button_row.addWidget(btn1)
        button_row.addWidget(btn2)
        button_row.addWidget(btn3)
        stack_layout.addLayout(button_row)
        
        stack_group.setLayout(stack_layout)
        layout.addWidget(stack_group)
        
        # Dialog buttons
        # --------------
        dialog_group = QGroupBox("Dialogs & Popups")
        dialog_layout = QHBoxLayout()
        
        # Message boxes
        info_btn = QPushButton("Info Dialog")
        info_btn.clicked.connect(self.show_info_dialog)
        dialog_layout.addWidget(info_btn)
        
        warning_btn = QPushButton("Warning Dialog")
        warning_btn.clicked.connect(self.show_warning_dialog)
        dialog_layout.addWidget(warning_btn)
        
        question_btn = QPushButton("Question Dialog")
        question_btn.clicked.connect(self.show_question_dialog)
        dialog_layout.addWidget(question_btn)
        
        # File dialog
        file_btn = QPushButton("Open File")
        file_btn.clicked.connect(self.show_file_dialog)
        dialog_layout.addWidget(file_btn)
        
        # Color dialog
        color_btn = QPushButton("Choose Color")
        color_btn.clicked.connect(self.show_color_dialog)
        dialog_layout.addWidget(color_btn)
        
        # Font dialog
        font_btn = QPushButton("Choose Font")
        font_btn.clicked.connect(self.show_font_dialog)
        dialog_layout.addWidget(font_btn)
        
        # Custom dialog
        custom_btn = QPushButton("Custom Dialog")
        custom_btn.clicked.connect(self.show_custom_dialog)
        dialog_layout.addWidget(custom_btn)
        
        dialog_group.setLayout(dialog_layout)
        layout.addWidget(dialog_group)
        
        # Threading demo
        # --------------
        thread_group = QGroupBox("Threading - Background Tasks")
        thread_layout = QVBoxLayout()
        
        self.thread_progress = QProgressBar()
        self.thread_progress.setRange(0, 100)
        thread_layout.addWidget(self.thread_progress)
        
        thread_btn = QPushButton("Start Background Task")
        thread_btn.clicked.connect(self.start_background_task)
        thread_layout.addWidget(thread_btn)
        
        self.thread_label = QLabel("Status: Ready")
        thread_layout.addWidget(self.thread_label)
        
        thread_group.setLayout(thread_layout)
        layout.addWidget(thread_group)
        
        layout.addStretch()
        widget.setLayout(layout)
        return widget
    
    def create_menu_bar(self):
        """
        MENU BAR - Application Menus
        ============================
        QMenuBar contains QMenu items, which contain QAction items.
        """
        
        menubar = self.menuBar()
        
        # File Menu
        file_menu = menubar.addMenu("&File")  # & creates Alt+F shortcut
        
        # QAction: Represents an action (menu item, toolbar button)
        new_action = QAction("&New", self)
        new_action.setShortcut("Ctrl+N")  # Keyboard shortcut
        new_action.setStatusTip("Create a new file")  # Shows in status bar
        new_action.triggered.connect(self.on_new_file)
        file_menu.addAction(new_action)
        
        open_action = QAction("&Open", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self.show_file_dialog)
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()  # Visual separator line
        
        exit_action = QAction("E&xit", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Edit Menu
        edit_menu = menubar.addMenu("&Edit")
        edit_menu.addAction("&Copy")
        edit_menu.addAction("&Paste")
        
        # View Menu
        view_menu = menubar.addMenu("&View")
        view_menu.addAction("&Zoom In")
        view_menu.addAction("&Zoom Out")
        
        # Help Menu
        help_menu = menubar.addMenu("&Help")
        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_toolbar(self):
        """
        TOOLBAR - Quick Access Buttons
        ==============================
        QToolBar provides quick access to common actions.
        """
        
        toolbar = QToolBar("Main Toolbar")
        toolbar.setMovable(True)  # Can be dragged
        
        self.addToolBar(toolbar)
        
        # Add actions
        new_action = QAction("New", self)
        new_action.triggered.connect(self.on_new_file)
        toolbar.addAction(new_action)
        
        toolbar.addSeparator()
        
        save_action = QAction("Save", self)
        toolbar.addAction(save_action)
        
        toolbar.addWidget(QLabel("  Search: "))
        search_box = QLineEdit()
        search_box.setMaximumWidth(200)
        toolbar.addWidget(search_box)
    
    def create_status_bar(self):
        """
        STATUS BAR - Bottom Information Display
        =======================================
        QStatusBar shows temporary and permanent messages.
        """
        
        statusbar = self.statusBar()
        
        # Temporary message (disappears after timeout)
        statusbar.showMessage("Application ready", 3000)  # 3000ms = 3 seconds
        
        # Permanent widget in status bar
        permanent_label = QLabel("Connected")
        statusbar.addPermanentWidget(permanent_label)
    
    # Signal Handlers (Slots)
    # =======================
    
    def on_text_changed(self, text):
        """Called when QLineEdit text changes"""
        print(f"Text changed: {text}")
        self.statusBar().showMessage(f"Text: {text}", 2000)
    
    def on_button_clicked(self):
        """Called when button is clicked"""
        QMessageBox.information(self, "Info", "Button was clicked!")
    
    def on_checkbox_changed(self, state):
        """Called when checkbox state changes"""
        states = {0: "Unchecked", 1: "Partially Checked", 2: "Checked"}
        print(f"Checkbox: {states.get(state, 'Unknown')}")
    
    def on_spinbox_changed(self, value):
        """Called when spinbox value changes"""
        self.progress.setValue(value)
        self.slider.setValue(value)
    
    def on_slider_changed(self, value):
        """Called when slider value changes"""
        self.spinbox.setValue(value)
        self.progress.setValue(value)
    
    def on_combo_changed(self, index):
        """Called when combo selection changes"""
        print(f"Combo index: {index}")
    
    def on_combo_text_changed(self, text):
        """Called when combo text changes"""
        print(f"Combo text: {text}")
    
    def on_list_item_clicked(self, item):
        """Called when list item is clicked"""
        print(f"List item: {item.text()}")
    
    def on_new_file(self):
        """File > New action"""
        self.statusBar().showMessage("New file created", 2000)
    
    # Dialog Methods
    # ==============
    
    def show_info_dialog(self):
        """QMessageBox.information - Info dialog"""
        QMessageBox.information(
            self,  # Parent
            "Information",  # Title
            "This is an information dialog.",  # Message
            QMessageBox.Ok  # Buttons
        )
    
    def show_warning_dialog(self):
        """QMessageBox.warning - Warning dialog"""
        QMessageBox.warning(
            self,
            "Warning",
            "This is a warning dialog!",
            QMessageBox.Ok | QMessageBox.Cancel  # Multiple buttons
        )
    
    def show_question_dialog(self):
        """QMessageBox.question - Question dialog"""
        reply = QMessageBox.question(
            self,
            "Question",
            "Do you want to proceed?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No  # Default button
        )
        
        if reply == QMessageBox.Yes:
            print("User clicked Yes")
        else:
            print("User clicked No")
    
    def show_file_dialog(self):
        """QFileDialog - File selection"""
        filename, filter_type = QFileDialog.getOpenFileName(
            self,
            "Open File",  # Dialog title
            "",  # Starting directory
            "All Files (*);;Text Files (*.txt);;Python Files (*.py)"  # Filters
        )
        
        if filename:
            self.statusBar().showMessage(f"Selected: {filename}", 3000)
            print(f"Selected file: {filename}")
    
    def show_color_dialog(self):
        """QColorDialog - Color picker"""
        color = QColorDialog.getColor()
        
        if color.isValid():
            print(f"Selected color: {color.name()}")
            # Apply color to a widget
            self.setStyleSheet(f"QMainWindow {{ background-color: {color.name()}; }}")
    
    def show_font_dialog(self):
        """QFontDialog - Font picker"""
        ok, font = QFontDialog.getFont()
        
        if ok:
            print(f"Selected font: {font.family()}, {font.pointSize()}pt")
            # Apply font
            self.setFont(font)
    
    def show_custom_dialog(self):
        """Custom QDialog"""
        dialog = CustomDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            print(f"Dialog data: {data}")
    
    def show_about(self):
        """About dialog"""
        QMessageBox.about(
            self,
            "About",
            "<h2>PyQt5 Complete Demo</h2>"
            "<p>Version 1.0</p>"
            "<p>A comprehensive demonstration of all PyQt5 widgets.</p>"
        )
    
    def start_background_task(self):
        """Start a background thread"""
        self.thread = WorkerThread()
        self.thread.progress.connect(self.update_progress)
        self.thread.finished.connect(self.task_finished)
        self.thread.start()
        
        self.thread_label.setText("Status: Running...")
    
    def update_progress(self, value):
        """Update progress bar from thread"""
        self.thread_progress.setValue(value)
    
    def task_finished(self):
        """Called when thread finishes"""
        self.thread_label.setText("Status: Completed!")
        QMessageBox.information(self, "Done", "Background task completed!")


"""
DETAILED EXPLANATIONS
=====================

1. SIGNALS & SLOTS
------------------
Signals and slots are Qt's event handling mechanism.

Signal: Emitted when an event occurs (button click, text change)
Slot: Function called when signal is emitted

Connection syntax:
widget.signal.connect(slot_function)

Example:
button.clicked.connect(self.on_button_clicked)

Built-in signals by widget:
- QPushButton: clicked, pressed, released
- QLineEdit: textChanged, returnPressed, editingFinished
- QComboBox: currentIndexChanged, currentTextChanged
- QSpinBox: valueChanged
- QSlider: valueChanged, sliderPressed, sliderReleased
- QCheckBox: stateChanged, toggled


2. CUSTOM SIGNALS
-----------------
You can create custom signals:

from PyQt5.QtCore import pyqtSignal

class MyWidget(QWidget):
    my_signal = pyqtSignal(str)  # Signal with string parameter
    
    def some_method(self):
        self.my_signal.emit("Hello")  # Emit the signal


3. LAMBDA FUNCTIONS IN SLOTS
-----------------------------
Use lambda to pass parameters:

button.clicked.connect(lambda: self.function_with_params(arg1, arg2))


4. WIDGET PROPERTIES
--------------------
Common properties (getters/setters):
- setEnabled(bool): Enable/disable widget
- setVisible(bool): Show/hide widget
- setStyleSheet(str): Apply CSS-like styling
- setToolTip(str): Set hover tooltip
- setFont(QFont): Set font
- setMinimumSize(w, h): Minimum size
- setMaximumSize(w, h): Maximum size
- setSizePolicy(h, v): How widget grows


5. STYLE SHEETS (QSS)
---------------------
QSS is like CSS for Qt. Apply with setStyleSheet():

widget.setStyleSheet('''
    QPushButton {
        background-color: #3498db;
        color: white;
        border: none;
        padding: 10px;
        border-radius: 5px;
    }
    QPushButton:hover {
        background-color: #2980b9;
    }
    QPushButton:pressed {
        background-color: #1f6396;
    }
''')


6. LAYOUTS vs setGeometry()
---------------------------
DON'T USE setGeometry() for production apps!

❌ Bad: widget.setGeometry(10, 10, 100, 30)
✅ Good: layout.addWidget(widget)

Reasons:
- Layouts handle window resizing automatically
- Layouts adapt to different screen sizes
- Layouts respect minimum/maximum sizes


7. PARENT-CHILD RELATIONSHIPS
------------------------------
Widgets can have parent-child relationships:

child = QWidget(parent)

Benefits:
- Child deleted when parent deleted (memory management)
- Child positioned relative to parent
- Child inherits some parent properties


8. MODAL vs MODELESS DIALOGS
-----------------------------
Modal: Blocks interaction with other windows
dialog.exec_()  # Modal

Modeless: Allows interaction with other windows
dialog.show()   # Modeless


COMMON MISTAKES
===============
❌ Forgetting to call layout.addWidget()
❌ Creating widgets without storing reference (garbage collected)
❌ Using setGeometry() instead of layouts
❌ Not connecting signals to slots
❌ Blocking UI thread with long operations
❌ Not setting parent for dialogs (can cause memory leaks)


BEST PRACTICES
==============
✅ Use layouts, not absolute positioning
✅ Connect signals after widget creation
✅ Use threading for long operations
✅ Set tooltips for better UX
✅ Use QSS for consistent styling
✅ Always set parent for child widgets
✅ Use QSettings to save user preferences
✅ Handle exceptions in slot functions
"""
