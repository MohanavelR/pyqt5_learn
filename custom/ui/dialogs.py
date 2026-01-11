"""
Custom Dialogs - QDialog Implementation
========================================
QDialog is the base class for custom dialog windows.
"""

from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QTextEdit, QPushButton,
    QDialogButtonBox, QSpinBox, QComboBox
)
from PyQt5.QtCore import Qt


class CustomDialog(QDialog):
    """
    QDialog - Custom Dialog Window
    ===============================
    
    QDialog is used for:
    - Settings windows
    - Input forms
    - Confirmation prompts
    - Any temporary window that needs user interaction
    
    Key Methods:
    - exec_(): Show dialog modally (blocks parent)
    - accept(): Close with Accepted result
    - reject(): Close with Rejected result
    - result(): Get dialog result (Accepted/Rejected)
    
    Dialog Results:
    - QDialog.Accepted (1): User clicked OK/Accept
    - QDialog.Rejected (0): User clicked Cancel/closed window
    """
    
    def __init__(self, parent=None):
        """
        Initialize custom dialog
        
        Parameters:
        - parent: Parent widget (important for proper memory management)
        """
        super().__init__(parent)
        
        # Dialog properties
        self.setWindowTitle("Custom Dialog Example")
        self.setModal(True)  # Blocks interaction with parent
        
        # setWindowFlags(): Control window behavior
        # Qt.Dialog: Standard dialog
        # Qt.WindowCloseButtonHint: Show close button
        # Qt.WindowTitleHint: Show title bar
        self.setWindowFlags(Qt.Dialog | Qt.WindowCloseButtonHint)
        
        # Set minimum size
        self.setMinimumWidth(400)
        
        self.init_ui()
    
    def init_ui(self):
        """Build dialog UI"""
        
        layout = QVBoxLayout()
        
        # Form section
        form_layout = QFormLayout()
        
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter your name...")
        form_layout.addRow("Name:", self.name_input)
        
        self.age_input = QSpinBox()
        self.age_input.setRange(1, 120)
        self.age_input.setValue(25)
        form_layout.addRow("Age:", self.age_input)
        
        self.country_input = QComboBox()
        self.country_input.addItems(["USA", "UK", "Canada", "Australia", "India"])
        form_layout.addRow("Country:", self.country_input)
        
        self.comments_input = QTextEdit()
        self.comments_input.setPlaceholderText("Additional comments...")
        self.comments_input.setMaximumHeight(100)
        form_layout.addRow("Comments:", self.comments_input)
        
        layout.addLayout(form_layout)
        
        # QDialogButtonBox - Standard dialog buttons
        # ==========================================
        # Provides standard buttons: OK, Cancel, Apply, Close, etc.
        # Automatically connects to accept()/reject()
        
        self.button_box = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        
        # Standard buttons:
        # - Ok: Accepts dialog
        # - Cancel: Rejects dialog
        # - Apply: Applies changes without closing
        # - Close: Closes dialog
        # - Yes/No: For questions
        # - Help: Shows help
        
        # Connect signals
        self.button_box.accepted.connect(self.accept)  # OK button
        self.button_box.rejected.connect(self.reject)  # Cancel button
        
        layout.addWidget(self.button_box)
        
        self.setLayout(layout)
    
    def accept(self):
        """
        Called when OK/Accept is clicked
        Override to add validation before closing
        """
        
        # Validate input
        if not self.name_input.text().strip():
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Validation Error", "Name is required!")
            return  # Don't close dialog
        
        # If validation passes, close dialog with Accepted result
        super().accept()
    
    def get_data(self):
        """
        Retrieve data from dialog
        Call this after exec_() returns Accepted
        """
        return {
            'name': self.name_input.text(),
            'age': self.age_input.value(),
            'country': self.country_input.currentText(),
            'comments': self.comments_input.toPlainText()
        }


class ConfirmDialog(QDialog):
    """
    Simple confirmation dialog
    Alternative to QMessageBox for custom layouts
    """
    
    def __init__(self, title, message, parent=None):
        super().__init__(parent)
        
        self.setWindowTitle(title)
        self.setModal(True)
        
        layout = QVBoxLayout()
        
        # Message
        message_label = QLabel(message)
        message_label.setWordWrap(True)
        layout.addWidget(message_label)
        
        # Buttons
        button_box = QDialogButtonBox(
            QDialogButtonBox.Yes | QDialogButtonBox.No
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        
        layout.addWidget(button_box)
        
        self.setLayout(layout)


class ProgressDialog(QDialog):
    """
    Dialog with progress bar
    Useful for long-running operations
    """
    
    def __init__(self, title, parent=None):
        super().__init__(parent)
        
        from PyQt5.QtWidgets import QProgressBar
        
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumWidth(300)
        
        # Remove close button - force user to wait
        self.setWindowFlags(Qt.Dialog | Qt.WindowTitleHint)
        
        layout = QVBoxLayout()
        
        self.status_label = QLabel("Processing...")
        layout.addWidget(self.status_label)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        layout.addWidget(self.progress_bar)
        
        self.setLayout(layout)
    
    def update_progress(self, value, status=""):
        """Update progress and status"""
        self.progress_bar.setValue(value)
        if status:
            self.status_label.setText(status)


"""
DIALOG USAGE PATTERNS
======================

1. MODAL DIALOG (Blocks parent)
-------------------------------
dialog = CustomDialog(self)
result = dialog.exec_()  # Blocks here until dialog closes

if result == QDialog.Accepted:
    data = dialog.get_data()
    print(f"User data: {data}")
else:
    print("Dialog cancelled")


2. MODELESS DIALOG (Non-blocking)
---------------------------------
self.dialog = CustomDialog(self)  # Store reference!
self.dialog.show()  # Returns immediately

# Must store reference or dialog will be garbage collected
# For modeless dialogs, connect finished signal:
self.dialog.finished.connect(self.on_dialog_closed)


3. QUICK CONFIRMATION
---------------------
reply = QMessageBox.question(
    self, 'Confirm', 'Are you sure?',
    QMessageBox.Yes | QMessageBox.No
)

if reply == QMessageBox.Yes:
    # User confirmed
    pass


4. INPUT DIALOG (Simple input)
------------------------------
from PyQt5.QtWidgets import QInputDialog

text, ok = QInputDialog.getText(self, 'Input', 'Enter name:')
if ok and text:
    print(f"Name: {text}")

# Also available:
# - getInt(): Integer input
# - getDouble(): Float input
# - getItem(): Choose from list


5. FILE DIALOG
--------------
from PyQt5.QtWidgets import QFileDialog

# Open file
filename, _ = QFileDialog.getOpenFileName(
    self, 'Open File', '', 'All Files (*)'
)

# Save file
filename, _ = QFileDialog.getSaveFileName(
    self, 'Save File', '', 'Text Files (*.txt)'
)

# Open directory
directory = QFileDialog.getExistingDirectory(
    self, 'Select Directory'
)


6. COLOR PICKER
---------------
from PyQt5.QtWidgets import QColorDialog

color = QColorDialog.getColor()
if color.isValid():
    print(f"RGB: {color.red()}, {color.green()}, {color.blue()}")
    print(f"Hex: {color.name()}")


7. FONT PICKER
--------------
from PyQt5.QtWidgets import QFontDialog

ok, font = QFontDialog.getFont()
if ok:
    widget.setFont(font)


DIALOG BEST PRACTICES
=====================
✅ Always set parent widget
✅ Use setModal(True) for dialogs that need focus
✅ Validate input in accept() method
✅ Provide clear labels and placeholders
✅ Use standard buttons when possible
✅ Store reference for modeless dialogs
✅ Set appropriate window flags
✅ Use QSettings to remember dialog size/position

❌ Don't create dialogs without parent
❌ Don't forget to validate user input
❌ Don't use exec_() in a loop (UI freeze)
❌ Don't create many dialogs without cleaning up
"""