# Complete PyQt5 Production Guide
## Comprehensive Reference for All Widgets and Features

---

## Table of Contents

1. [Project Structure](#project-structure)
2. [Quick Start](#quick-start)
3. [Widget Reference](#widget-reference)
4. [Layout Reference](#layout-reference)
5. [Signals & Slots](#signals--slots)
6. [Threading](#threading)
7. [Styling (QSS)](#styling-qss)
8. [Best Practices](#best-practices)
9. [Common Patterns](#common-patterns)
10. [Interview Questions](#interview-questions)

---

## Project Structure

```
project/
├── main.py                 # Application entry point
├── ui/
│   ├── __init__.py
│   ├── main_window.py     # Main window implementation
│   ├── dialogs.py         # Custom dialogs
│   └── widgets/           # Custom widget components
├── resources/
│   ├── icons/             # Application icons
│   ├── images/            # Images and graphics
│   ├── style.qss          # Qt Style Sheets
│   └── icons.qrc          # Qt Resource file (optional)
├── utils/
│   ├── __init__.py
│   ├── threads.py         # Threading utilities
│   ├── helpers.py         # Helper functions
│   └── model_view.py      # Model-View classes
├── tests/                 # Unit tests
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

---

## Quick Start

### Minimal PyQt5 Application

```python
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

app = QApplication(sys.argv)

# Create main window
window = QWidget()
window.setWindowTitle("My First PyQt5 App")
window.setGeometry(100, 100, 400, 300)

# Create layout
layout = QVBoxLayout()

# Add widgets
button = QPushButton("Click Me!")
button.clicked.connect(lambda: print("Button clicked!"))
layout.addWidget(button)

window.setLayout(layout)
window.show()

sys.exit(app.exec_())
```

---

## Widget Reference

### Input Widgets

| Widget | Purpose | Key Methods | Signals |
|--------|---------|-------------|---------|
| `QLineEdit` | Single-line text | `text()`, `setText()`, `setPlaceholderText()` | `textChanged`, `returnPressed` |
| `QTextEdit` | Multi-line rich text | `toPlainText()`, `setPlainText()`, `toHtml()` | `textChanged` |
| `QPlainTextEdit` | Multi-line plain text | `toPlainText()`, `setPlainText()` | `textChanged` |
| `QPushButton` | Standard button | `setText()`, `setIcon()`, `setEnabled()` | `clicked`, `pressed`, `released` |
| `QCheckBox` | Toggle checkbox | `isChecked()`, `setChecked()` | `stateChanged`, `toggled` |
| `QRadioButton` | One-of-many selection | `isChecked()`, `setChecked()` | `toggled` |
| `QComboBox` | Dropdown list | `addItem()`, `currentText()`, `currentIndex()` | `currentIndexChanged` |
| `QSpinBox` | Integer input | `value()`, `setValue()`, `setRange()` | `valueChanged` |
| `QDoubleSpinBox` | Float input | `value()`, `setValue()`, `setDecimals()` | `valueChanged` |
| `QSlider` | Slide selector | `value()`, `setValue()`, `setRange()` | `valueChanged`, `sliderMoved` |
| `QDateEdit` | Date picker | `date()`, `setDate()` | `dateChanged` |
| `QTimeEdit` | Time picker | `time()`, `setTime()` | `timeChanged` |
| `QDateTimeEdit` | Date & time picker | `dateTime()`, `setDateTime()` | `dateTimeChanged` |

### Display Widgets

| Widget | Purpose | Key Methods |
|--------|---------|-------------|
| `QLabel` | Text/image display | `setText()`, `setPixmap()`, `setAlignment()` |
| `QProgressBar` | Progress indicator | `setValue()`, `setRange()`, `setTextVisible()` |
| `QFrame` | Visual separator | `setFrameShape()`, `setFrameShadow()` |

### Container Widgets

| Widget | Purpose | Key Methods |
|--------|---------|-------------|
| `QGroupBox` | Titled container | `setTitle()`, `setCheckable()` |
| `QTabWidget` | Tabbed pages | `addTab()`, `currentIndex()`, `setTabPosition()` |
| `QScrollArea` | Scrollable area | `setWidget()`, `setWidgetResizable()` |
| `QStackedWidget` | Multiple pages (one visible) | `addWidget()`, `setCurrentIndex()` |

### List/Tree/Table Widgets

| Widget | Purpose | Use Case |
|--------|---------|----------|
| `QListWidget` | Simple list | Small lists, simple display |
| `QTreeWidget` | Hierarchical tree | Folder structures, categories |
| `QTableWidget` | Simple table | Small tables, simple data |
| `QListView` + Model | Advanced list | Large datasets, custom rendering |
| `QTreeView` + Model | Advanced tree | Large datasets, complex structures |
| `QTableView` + Model | Advanced table | Large datasets, sorting, filtering |

---

## Layout Reference

### QVBoxLayout (Vertical)

```python
layout = QVBoxLayout()
layout.addWidget(widget1)      # Top
layout.addWidget(widget2)      # Middle
layout.addWidget(widget3)      # Bottom
layout.addStretch()            # Expandable space

# Spacing and margins
layout.setSpacing(10)          # Gap between widgets
layout.setContentsMargins(15, 15, 15, 15)  # Left, Top, Right, Bottom
```

### QHBoxLayout (Horizontal)

```python
layout = QHBoxLayout()
layout.addWidget(widget1)      # Left
layout.addWidget(widget2)      # Center
layout.addWidget(widget3)      # Right

# Add expandable space
layout.addStretch(1)
```

### QGridLayout (Grid)

```python
layout = QGridLayout()
# addWidget(widget, row, col, rowSpan, colSpan)
layout.addWidget(label1, 0, 0)           # Row 0, Col 0
layout.addWidget(input1, 0, 1, 1, 2)     # Row 0, Col 1-2 (spans 2 columns)
layout.addWidget(label2, 1, 0)
layout.addWidget(input2, 1, 1)

# Make rows/columns stretchable
layout.setRowStretch(2, 1)
layout.setColumnStretch(1, 1)
```

### QFormLayout (Forms)

```python
layout = QFormLayout()
layout.addRow("Name:", name_input)
layout.addRow("Email:", email_input)
layout.addRow("Age:", age_spinbox)

# Alignment
layout.setLabelAlignment(Qt.AlignRight)
layout.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
```

### Nested Layouts

```python
main_layout = QVBoxLayout()

# Top section (horizontal)
top_layout = QHBoxLayout()
top_layout.addWidget(button1)
top_layout.addWidget(button2)
main_layout.addLayout(top_layout)

# Bottom section (grid)
grid = QGridLayout()
grid.addWidget(widget1, 0, 0)
grid.addWidget(widget2, 0, 1)
main_layout.addLayout(grid)
```

---

## Signals & Slots

### Connecting Signals

```python
# Method 1: Named function
def on_button_clicked():
    print("Clicked!")

button.clicked.connect(on_button_clicked)

# Method 2: Lambda (for parameters)
button.clicked.connect(lambda: self.process(arg1, arg2))

# Method 3: Class method
button.clicked.connect(self.handle_click)

# Method 4: Built-in slot
button.clicked.connect(widget.hide)
```

### Custom Signals

```python
from PyQt5.QtCore import pyqtSignal, QObject

class MyWidget(QObject):
    # Define signals
    data_updated = pyqtSignal(str)           # With string parameter
    progress_changed = pyqtSignal(int)        # With int parameter
    error_occurred = pyqtSignal(str, int)     # Multiple parameters
    
    def process_data(self):
        # Emit signals
        self.data_updated.emit("Processing...")
        self.progress_changed.emit(50)
        self.error_occurred.emit("Error message", 404)

# Connect to signals
widget = MyWidget()
widget.data_updated.connect(lambda msg: print(msg))
widget.progress_changed.connect(progress_bar.setValue)
```

### Common Widget Signals

```python
# QPushButton
button.clicked.connect(handler)
button.pressed.connect(handler)
button.released.connect(handler)

# QLineEdit
line_edit.textChanged.connect(handler)        # Every character
line_edit.returnPressed.connect(handler)      # Enter key
line_edit.editingFinished.connect(handler)    # Focus lost

# QComboBox
combo.currentIndexChanged.connect(handler)    # Index changed
combo.currentTextChanged.connect(handler)     # Text changed

# QCheckBox
checkbox.stateChanged.connect(handler)        # State changed (0/1/2)
checkbox.toggled.connect(handler)             # Boolean toggle

# QSpinBox
spinbox.valueChanged.connect(handler)         # Value changed

# QSlider
slider.valueChanged.connect(handler)          # Value changed
slider.sliderPressed.connect(handler)         # Slider grabbed
slider.sliderReleased.connect(handler)        # Slider released
```

---

## Threading

### QThread Example

```python
from PyQt5.QtCore import QThread, pyqtSignal
import time

class WorkerThread(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal()
    
    def run(self):
        for i in range(101):
            time.sleep(0.05)
            self.progress.emit(i)
        self.finished.emit()

# Usage
thread = WorkerThread()
thread.progress.connect(progress_bar.setValue)
thread.finished.connect(lambda: print("Done!"))
thread.start()
```

### QRunnable Example

```python
from PyQt5.QtCore import QRunnable, QThreadPool, pyqtSignal, QObject

class WorkerSignals(QObject):
    result = pyqtSignal(object)

class Worker(QRunnable):
    def __init__(self, fn):
        super().__init__()
        self.fn = fn
        self.signals = WorkerSignals()
    
    def run(self):
        result = self.fn()
        self.signals.result.emit(result)

# Usage
pool = QThreadPool.globalInstance()
worker = Worker(lambda: "Result")
worker.signals.result.connect(print)
pool.start(worker)
```

### Threading Rules

✅ **DO:**
- Use signals to communicate with UI
- Handle exceptions in `run()`
- Store thread reference (`self.thread = ...`)
- Use threading for I/O operations

❌ **DON'T:**
- Modify UI directly from thread
- Create UI widgets in thread
- Start same thread twice
- Forget to store thread reference

---

## Styling (QSS)

### Inline Styling

```python
button.setStyleSheet("""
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
""")
```

### Application-Wide Styling

```python
app = QApplication(sys.argv)

# Load from file
with open('style.qss', 'r') as f:
    app.setStyleSheet(f.read())
```

### Object-Specific Styling

```python
# Set object name
button.setObjectName("dangerButton")

# Style by object name
app.setStyleSheet("""
    QPushButton#dangerButton {
        background-color: red;
    }
""")
```

### Common QSS Properties

```css
/* Colors */
background-color: #ffffff;
color: #000000;
border-color: #cccccc;

/* Border */
border: 1px solid #000000;
border-radius: 5px;
border-style: solid | dashed | dotted;

/* Spacing */
padding: 10px;
margin: 5px;

/* Text */
font-size: 14px;
font-weight: bold;
font-family: Arial;
text-align: left | center | right;

/* Size */
min-width: 100px;
max-width: 200px;
min-height: 30px;
max-height: 100px;
```

---

## Best Practices

### 1. Project Organization

✅ **DO:**
```python
# Separate concerns
ui/            # UI components
utils/         # Utilities
resources/     # Assets
tests/         # Tests
```

❌ **DON'T:**
```python
# Everything in one file
main.py  # 3000 lines of code
```

### 2. Use Layouts, Not setGeometry()

✅ **DO:**
```python
layout = QVBoxLayout()
layout.addWidget(widget)
```

❌ **DON'T:**
```python
widget.setGeometry(10, 10, 100, 30)  # Doesn't resize
```

### 3. Signal Connection

✅ **DO:**
```python
button.clicked.connect(self.handle_click)
```

❌ **DON'T:**
```python
button.clicked.connect(lambda: self.handle_click())  # Unnecessary lambda
```

### 4. Resource Management

✅ **DO:**
```python
self.thread = WorkerThread()  # Store reference
self.thread.start()
```

❌ **DON'T:**
```python
WorkerThread().start()  # Garbage collected!
```

### 5. Error Handling

✅ **DO:**
```python
try:
    with open(file, 'r') as f:
        data = f.read()
except FileNotFoundError:
    QMessageBox.warning(self, "Error", "File not found")
```

❌ **DON'T:**
```python
data = open(file).read()  # No error handling
```

---

## Common Patterns

### Splash Screen

```python
from PyQt5.QtWidgets import QSplashScreen
from PyQt5.QtGui import QPixmap

app = QApplication(sys.argv)

splash = QSplashScreen(QPixmap("splash.png"))
splash.show()
app.processEvents()

# Load application
main_window = MainWindow()
main_window.show()

splash.finish(main_window)
```

### Settings Persistence

```python
from PyQt5.QtCore import QSettings

# Save settings
def closeEvent(self, event):
    settings = QSettings("MyCompany", "MyApp")
    settings.setValue("geometry", self.saveGeometry())
    event.accept()

# Load settings
def __init__(self):
    settings = QSettings("MyCompany", "MyApp")
    if settings.contains("geometry"):
        self.restoreGeometry(settings.value("geometry"))
```

### Progress Dialog

```python
from PyQt5.QtWidgets import QProgressDialog
from PyQt5.QtCore import Qt

progress = QProgressDialog("Processing...", "Cancel", 0, 100, self)
progress.setWindowModality(Qt.WindowModal)

for i in range(101):
    if progress.wasCanceled():
        break
    # Do work
    progress.setValue(i)
```

### Context Menu

```python
def contextMenuEvent(self, event):
    menu = QMenu(self)
    
    copy_action = menu.addAction("Copy")
    paste_action = menu.addAction("Paste")
    menu.addSeparator()
    delete_action = menu.addAction("Delete")
    
    action = menu.exec_(self.mapToGlobal(event.pos()))
    
    if action == copy_action:
        self.copy()
    elif action == paste_action:
        self.paste()
```

---

## Interview Questions

### Q1: What's the difference between QWidget and QMainWindow?

**Answer:** 
- `QWidget` is the base class for all UI objects. It's a blank canvas.
- `QMainWindow` provides a standard application window with menu bar, toolbars, status bar, and central widget area.
- Use `QMainWindow` for full-featured applications, `QWidget` for simple windows or custom widgets.

### Q2: Explain signals and slots.

**Answer:**
Signals and slots are Qt's event handling mechanism:
- **Signal**: Emitted when an event occurs (e.g., button clicked)
- **Slot**: Function called when signal is emitted
- Connection: `widget.signal.connect(slot_function)`
- They're type-safe and thread-safe
- One signal can connect to multiple slots
- One slot can connect to multiple signals

### Q3: When should you use threading?

**Answer:**
Use threading for:
- Long-running operations (file I/O, network requests)
- Heavy computations
- Any operation that would freeze the UI

Rules:
- Never modify UI from worker thread (use signals)
- Use `QThread` for long tasks needing control
- Use `QRunnable` for short, fire-and-forget tasks
- Always handle exceptions in `run()`

### Q4: What's the Model-View pattern?

**Answer:**
Model-View separates data (Model) from presentation (View):
- **Model**: Stores data, emits signals on changes
- **View**: Displays data, handles user interaction
- **Benefits**: Reusable models, multiple views, better testing

Use for large datasets or when you need sorting/filtering.

### Q5: How do you style PyQt5 applications?

**Answer:**
Three ways:
1. **QSS** (Qt Style Sheets): CSS-like syntax
2. **setPalette()**: Programmatic color changes
3. **Custom painting**: Override `paintEvent()`

QSS is most common and flexible.

### Q6: What's the difference between modal and modeless dialogs?

**Answer:**
- **Modal** (`exec_()`): Blocks interaction with other windows
- **Modeless** (`show()`): Allows interaction with other windows

Use modal for critical decisions, modeless for tool windows.

### Q7: How do you prevent memory leaks?

**Answer:**
- Set parent for child widgets (auto-deleted with parent)
- Use `deleteLater()` instead of `del`
- Store thread references
- Disconnect signals when done
- Don't create cyclic references

### Q8: What's QSettings used for?

**Answer:**
`QSettings` stores application settings persistently:
- Windows: Registry
- macOS: .plist files
- Linux: .conf files

Use for user preferences, window state, recent files, etc.

---

## Quick Reference Card

### Most Common Widgets
```python
QWidget, QMainWindow, QDialog          # Windows
QPushButton, QLabel, QLineEdit         # Basic widgets
QVBoxLayout, QHBoxLayout, QGridLayout  # Layouts
QMessageBox, QFileDialog               # Dialogs
QTableView, QListView                  # Views
```

### Most Common Signals
```python
clicked                  # QPushButton
textChanged             # QLineEdit
currentIndexChanged     # QComboBox
valueChanged            # QSpinBox, QSlider
```

### Most Common Methods
```python
show(), hide(), close()              # Visibility
setText(), text()                    # Text
setValue(), value()                  # Values
addWidget()                          # Layouts
connect()                            # Signals
```

---

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python main.py

# Or with virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
python main.py
```

---

## Additional Resources

- **Official Docs**: https://doc.qt.io/qtforpython/
- **PyQt5 Tutorial**: https://www.riverbankcomputing.com/static/Docs/PyQt5/
- **Qt Designer**: Visual UI designer tool
- **Qt Creator**: Full IDE for Qt development

---

## License

This guide is provided as educational material. PyQt5 itself is licensed under GPL/Commercial license.

---

**Last Updated**: January 2025  
**PyQt5 Version**: 5.15.10  
**Python Version**: 3.8+