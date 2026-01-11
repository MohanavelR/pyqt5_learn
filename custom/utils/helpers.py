"""
PyQt5 Helpers - Settings, Validation, Best Practices
=====================================================
This module contains utility functions and classes for:
- Persistent settings (QSettings)
- Input validation
- Common UI patterns
- Error handling
"""

from PyQt5.QtWidgets import QMessageBox, QFileDialog, QInputDialog
from PyQt5.QtCore import QSettings, QByteArray, QPoint, QSize
from PyQt5.QtGui import QRegExpValidator, QIntValidator, QDoubleValidator
import re
import os


class Settings:
    """
    QSettings - Persistent Application Settings
    ============================================
    
    QSettings stores application settings between sessions.
    Settings are saved to:
    - Windows: Registry
    - macOS: plist files
    - Linux: .conf files
    
    Organization and application name MUST be set in main():
    app.setOrganizationName("MyCompany")
    app.setApplicationName("MyApp")
    
    Usage:
    settings = Settings()
    settings.save_window_geometry(window)
    settings.restore_window_geometry(window)
    settings.set("key", value)
    value = settings.get("key", default_value)
    """
    
    def __init__(self):
        """Initialize QSettings"""
        self.settings = QSettings()
        # QSettings() uses org/app name from QApplication
        # Alternative: QSettings("MyCompany", "MyApp")
    
    def save_window_geometry(self, window):
        """
        Save window position and size
        Call this in closeEvent() or on exit
        """
        self.settings.setValue("geometry", window.saveGeometry())
        self.settings.setValue("window_state", window.saveState())
        self.settings.setValue("maximized", window.isMaximized())
    
    def restore_window_geometry(self, window):
        """
        Restore window position and size
        Call this in __init__() before show()
        """
        geometry = self.settings.value("geometry", QByteArray())
        if geometry:
            window.restoreGeometry(geometry)
        
        window_state = self.settings.value("window_state", QByteArray())
        if window_state:
            window.restoreState(window_state)
        
        # Restore maximized state
        if self.settings.value("maximized", False, type=bool):
            window.showMaximized()
    
    def set(self, key, value):
        """
        Save a setting
        
        Supported types:
        - str, int, float, bool
        - list, dict (converted to JSON)
        - QByteArray, QPoint, QSize, QColor, etc.
        """
        self.settings.setValue(key, value)
    
    def get(self, key, default=None, value_type=None):
        """
        Retrieve a setting
        
        Parameters:
        - key: Setting key
        - default: Default value if key doesn't exist
        - value_type: Expected type (int, str, bool, etc.)
        
        Returns:
        - Setting value or default
        """
        if value_type:
            return self.settings.value(key, default, type=value_type)
        return self.settings.value(key, default)
    
    def remove(self, key):
        """Remove a setting"""
        self.settings.remove(key)
    
    def clear_all(self):
        """Clear all settings"""
        self.settings.clear()
    
    def has(self, key):
        """Check if setting exists"""
        return self.settings.contains(key)
    
    def get_all_keys(self):
        """Get all setting keys"""
        return self.settings.allKeys()
    
    # Convenience methods for common settings
    
    def save_recent_files(self, file_paths, max_count=10):
        """Save list of recent files"""
        recent = file_paths[:max_count]
        self.set("recent_files", recent)
    
    def get_recent_files(self):
        """Get list of recent files"""
        return self.get("recent_files", [], list)
    
    def save_user_preference(self, key, value):
        """Save user preference"""
        self.set(f"preferences/{key}", value)
    
    def get_user_preference(self, key, default=None):
        """Get user preference"""
        return self.get(f"preferences/{key}", default)


class Validators:
    """
    Input Validation - QValidator Classes
    ======================================
    
    Qt provides built-in validators:
    - QIntValidator: Integer input
    - QDoubleValidator: Float input
    - QRegExpValidator: Regex pattern matching
    
    Usage:
    validator = QIntValidator(0, 100)
    line_edit.setValidator(validator)
    
    Custom validation can also be done in Python:
    - In real-time (textChanged signal)
    - On submit (validate before processing)
    """
    
    @staticmethod
    def integer_validator(minimum=None, maximum=None):
        """
        Integer validator
        
        Parameters:
        - minimum: Minimum allowed value
        - maximum: Maximum allowed value
        
        Returns:
        - QIntValidator instance
        """
        if minimum is not None and maximum is not None:
            return QIntValidator(minimum, maximum)
        return QIntValidator()
    
    @staticmethod
    def float_validator(minimum=None, maximum=None, decimals=2):
        """
        Float validator
        
        Parameters:
        - minimum: Minimum allowed value
        - maximum: Maximum allowed value
        - decimals: Number of decimal places
        
        Returns:
        - QDoubleValidator instance
        """
        validator = QDoubleValidator()
        if minimum is not None:
            validator.setBottom(minimum)
        if maximum is not None:
            validator.setTop(maximum)
        validator.setDecimals(decimals)
        validator.setNotation(QDoubleValidator.StandardNotation)
        return validator
    
    @staticmethod
    def email_validator():
        """
        Email validator using regex
        Basic email validation pattern
        """
        from PyQt5.QtCore import QRegExp
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        regex = QRegExp(pattern)
        return QRegExpValidator(regex)
    
    @staticmethod
    def phone_validator():
        """Phone number validator (US format)"""
        from PyQt5.QtCore import QRegExp
        pattern = r'^\d{3}-\d{3}-\d{4}$'  # Format: 123-456-7890
        regex = QRegExp(pattern)
        return QRegExpValidator(regex)
    
    @staticmethod
    def alphanumeric_validator():
        """Allow only letters and numbers"""
        from PyQt5.QtCore import QRegExp
        pattern = r'^[a-zA-Z0-9]+$'
        regex = QRegExp(pattern)
        return QRegExpValidator(regex)
    
    @staticmethod
    def validate_email(email):
        """
        Python-based email validation
        Returns True if valid, False otherwise
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_phone(phone):
        """Python-based phone validation"""
        # Remove spaces and dashes
        cleaned = re.sub(r'[\s-]', '', phone)
        return len(cleaned) == 10 and cleaned.isdigit()
    
    @staticmethod
    def validate_required(value):
        """Check if field is not empty"""
        return bool(str(value).strip())
    
    @staticmethod
    def validate_length(value, min_length=None, max_length=None):
        """Validate string length"""
        length = len(str(value))
        if min_length and length < min_length:
            return False
        if max_length and length > max_length:
            return False
        return True


class Dialogs:
    """
    Common Dialog Patterns
    =======================
    Reusable dialog functions for common operations
    """
    
    @staticmethod
    def show_error(parent, title, message):
        """Show error dialog"""
        QMessageBox.critical(parent, title, message)
    
    @staticmethod
    def show_warning(parent, title, message):
        """Show warning dialog"""
        QMessageBox.warning(parent, title, message)
    
    @staticmethod
    def show_info(parent, title, message):
        """Show info dialog"""
        QMessageBox.information(parent, title, message)
    
    @staticmethod
    def show_success(parent, title, message):
        """Show success dialog (info with custom icon)"""
        QMessageBox.information(parent, title, message)
    
    @staticmethod
    def confirm(parent, title, message):
        """
        Show confirmation dialog
        Returns True if user clicks Yes, False otherwise
        """
        reply = QMessageBox.question(
            parent, title, message,
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No  # Default button
        )
        return reply == QMessageBox.Yes
    
    @staticmethod
    def ask_save_changes(parent):
        """
        Ask if user wants to save changes before closing
        Returns: 'save', 'discard', or 'cancel'
        """
        reply = QMessageBox.question(
            parent,
            "Unsaved Changes",
            "Do you want to save your changes?",
            QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel,
            QMessageBox.Save
        )
        
        if reply == QMessageBox.Save:
            return 'save'
        elif reply == QMessageBox.Discard:
            return 'discard'
        else:
            return 'cancel'
    
    @staticmethod
    def get_text_input(parent, title, label, default=""):
        """
        Show text input dialog
        Returns (text, ok) tuple
        """
        text, ok = QInputDialog.getText(parent, title, label, text=default)
        return (text, ok)
    
    @staticmethod
    def get_int_input(parent, title, label, default=0, min_val=0, max_val=100):
        """
        Show integer input dialog
        Returns (value, ok) tuple
        """
        value, ok = QInputDialog.getInt(
            parent, title, label, default, min_val, max_val
        )
        return (value, ok)
    
    @staticmethod
    def get_choice(parent, title, label, choices, default=0):
        """
        Show dropdown choice dialog
        Returns (choice, ok) tuple
        """
        choice, ok = QInputDialog.getItem(
            parent, title, label, choices, default, False
        )
        return (choice, ok)
    
    @staticmethod
    def open_file(parent, title="Open File", file_filter="All Files (*)"):
        """
        Show file open dialog
        Returns selected file path or None
        """
        filename, _ = QFileDialog.getOpenFileName(parent, title, "", file_filter)
        return filename if filename else None
    
    @staticmethod
    def save_file(parent, title="Save File", file_filter="All Files (*)"):
        """
        Show file save dialog
        Returns selected file path or None
        """
        filename, _ = QFileDialog.getSaveFileName(parent, title, "", file_filter)
        return filename if filename else None
    
    @staticmethod
    def open_directory(parent, title="Select Directory"):
        """
        Show directory selection dialog
        Returns selected directory path or None
        """
        directory = QFileDialog.getExistingDirectory(parent, title)
        return directory if directory else None


class ErrorHandler:
    """
    Error Handling Utilities
    =========================
    Centralized error handling with user-friendly messages
    """
    
    @staticmethod
    def handle_file_error(parent, error, operation="opening"):
        """Handle file-related errors"""
        error_messages = {
            FileNotFoundError: f"File not found while {operation} file.",
            PermissionError: f"Permission denied while {operation} file.",
            IOError: f"I/O error occurred while {operation} file.",
        }
        
        error_type = type(error)
        message = error_messages.get(error_type, f"Error {operation} file: {str(error)}")
        
        Dialogs.show_error(parent, "File Error", message)
    
    @staticmethod
    def handle_network_error(parent, error):
        """Handle network-related errors"""
        Dialogs.show_error(
            parent,
            "Network Error",
            f"Network error occurred: {str(error)}\nPlease check your connection."
        )
    
    @staticmethod
    def handle_validation_error(parent, field_name, error_message):
        """Handle validation errors"""
        Dialogs.show_warning(
            parent,
            "Validation Error",
            f"Invalid {field_name}: {error_message}"
        )
    
    @staticmethod
    def handle_database_error(parent, error):
        """Handle database errors"""
        Dialogs.show_error(
            parent,
            "Database Error",
            f"Database operation failed: {str(error)}"
        )


class FormValidator:
    """
    Form Validation Helper
    =======================
    Validates entire forms and highlights errors
    """
    
    def __init__(self, parent):
        self.parent = parent
        self.errors = {}
    
    def add_rule(self, field_name, widget, validator_func, error_message):
        """
        Add validation rule
        
        Parameters:
        - field_name: Field identifier
        - widget: QWidget to validate
        - validator_func: Function that returns True if valid
        - error_message: Error message if validation fails
        """
        if field_name not in self.errors:
            self.errors[field_name] = []
        
        self.errors[field_name].append({
            'widget': widget,
            'validator': validator_func,
            'message': error_message
        })
    
    def validate_all(self):
        """
        Validate all fields
        Returns True if all valid, False otherwise
        """
        is_valid = True
        error_messages = []
        
        for field_name, rules in self.errors.items():
            for rule in rules:
                widget = rule['widget']
                validator = rule['validator']
                
                # Get widget value
                value = self._get_widget_value(widget)
                
                # Validate
                if not validator(value):
                    is_valid = False
                    error_messages.append(f"{field_name}: {rule['message']}")
                    
                    # Highlight widget
                    self._highlight_error(widget)
                else:
                    # Remove highlight
                    self._remove_highlight(widget)
        
        if not is_valid:
            Dialogs.show_warning(
                self.parent,
                "Validation Errors",
                "\n".join(error_messages)
            )
        
        return is_valid
    
    def _get_widget_value(self, widget):
        """Get value from widget"""
        from PyQt5.QtWidgets import QLineEdit, QTextEdit, QComboBox, QSpinBox
        
        if isinstance(widget, QLineEdit):
            return widget.text()
        elif isinstance(widget, QTextEdit):
            return widget.toPlainText()
        elif isinstance(widget, QComboBox):
            return widget.currentText()
        elif isinstance(widget, QSpinBox):
            return widget.value()
        return None
    
    def _highlight_error(self, widget):
        """Highlight widget with error styling"""
        widget.setStyleSheet("border: 2px solid red;")
    
    def _remove_highlight(self, widget):
        """Remove error highlighting"""
        widget.setStyleSheet("")


"""
USAGE EXAMPLES
==============

1. USING QSETTINGS
------------------
# In main window __init__:
settings = Settings()
settings.restore_window_geometry(self)

# In closeEvent:
def closeEvent(self, event):
    settings = Settings()
    settings.save_window_geometry(self)
    event.accept()

# Save/load custom settings:
settings.set("theme", "dark")
theme = settings.get("theme", "light")


2. INPUT VALIDATION
-------------------
# Using QValidator:
validator = Validators.integer_validator(0, 100)
line_edit.setValidator(validator)

# Python validation:
email = email_input.text()
if not Validators.validate_email(email):
    Dialogs.show_error(self, "Error", "Invalid email address")


3. FORM VALIDATION
------------------
validator = FormValidator(self)
validator.add_rule(
    "Email",
    self.email_input,
    Validators.validate_email,
    "Must be a valid email address"
)
validator.add_rule(
    "Name",
    self.name_input,
    lambda v: Validators.validate_length(v, min_length=2),
    "Must be at least 2 characters"
)

if validator.validate_all():
    # Process form
    pass


4. ERROR HANDLING
-----------------
try:
    with open(filename, 'r') as f:
        content = f.read()
except Exception as e:
    ErrorHandler.handle_file_error(self, e, "reading")


5. COMMON DIALOGS
-----------------
# Confirmation
if Dialogs.confirm(self, "Delete", "Are you sure?"):
    # Delete item
    pass

# File selection
filename = Dialogs.open_file(
    self,
    "Open Image",
    "Images (*.png *.jpg *.jpeg)"
)

# Save changes prompt
action = Dialogs.ask_save_changes(self)
if action == 'save':
    self.save()
elif action == 'cancel':
    return


BEST PRACTICES
==============

✅ Settings:
- Always save/restore window geometry
- Use QSettings for user preferences
- Group related settings with prefixes

✅ Validation:
- Validate on submit, not every keystroke
- Provide clear error messages
- Highlight invalid fields
- Use appropriate validator types

✅ Error Handling:
- Always use try/except for file I/O
- Show user-friendly error messages
- Log errors for debugging
- Don't expose technical details to users

✅ Dialogs:
- Use standard dialogs when possible
- Provide clear, concise messages
- Set appropriate default buttons
- Use modal dialogs for important decisions

❌ Common Mistakes:
- Forgetting to save settings on close
- No validation before processing data
- Exposing stack traces to users
- Too many confirmation dialogs
- Inconsistent dialog styling
"""