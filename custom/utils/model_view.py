"""
Model-View Architecture in PyQt5
=================================
Model-View separates data (Model) from presentation (View).

Benefits:
- Data and UI are independent
- Multiple views can show same data
- Easier testing and maintenance
- Better performance for large datasets

Components:
1. Model: Holds data, notifies views of changes
2. View: Displays data, handles user interaction
3. Delegate (optional): Custom rendering/editing

Qt Models:
- QAbstractItemModel: Base class (most flexible)
- QAbstractListModel: For lists
- QAbstractTableModel: For tables
- QStringListModel: Simple string list
- QStandardItemModel: General-purpose model

Qt Views:
- QListView: List display
- QTreeView: Tree display
- QTableView: Table display
"""

from PyQt5.QtCore import (
    Qt, QAbstractTableModel, QModelIndex, QVariant, 
    pyqtSignal, QSortFilterProxyModel
)
from PyQt5.QtWidgets import (
    QTableView, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QLabel, QHeaderView,
    QStyledItemDelegate, QSpinBox
)
from PyQt5.QtGui import QColor


class TableModel(QAbstractTableModel):
    """
    QAbstractTableModel - Custom Table Model
    =========================================
    
    Subclass QAbstractTableModel to create custom data models.
    
    Required Methods to Override:
    1. rowCount(parent): Return number of rows
    2. columnCount(parent): Return number of columns
    3. data(index, role): Return data for cell
    
    Optional Methods (for editing):
    4. setData(index, value, role): Set data
    5. flags(index): Return item flags (editable, selectable, etc.)
    
    Optional Methods (for headers):
    6. headerData(section, orientation, role): Return header labels
    
    Data Roles:
    - DisplayRole: Text to display
    - EditRole: Data for editing
    - BackgroundRole: Background color
    - ForegroundRole: Text color
    - FontRole: Font
    - TextAlignmentRole: Text alignment
    - ToolTipRole: Tooltip text
    """
    
    def __init__(self, data=None):
        super().__init__()
        
        # Internal data storage
        # data = [[row1_col1, row1_col2, ...], [row2_col1, row2_col2, ...], ...]
        self._data = data or []
        self._headers = ["Name", "Age", "City", "Salary"]
    
    def rowCount(self, parent=QModelIndex()):
        """Return number of rows"""
        return len(self._data)
    
    def columnCount(self, parent=QModelIndex()):
        """Return number of columns"""
        if len(self._data) > 0:
            return len(self._data[0])
        return len(self._headers)
    
    def data(self, index, role=Qt.DisplayRole):
        """
        Return data for a cell
        
        Parameters:
        - index: QModelIndex (row, column)
        - role: Data role (DisplayRole, EditRole, etc.)
        
        Returns:
        - Data as QVariant (or None/appropriate Python type)
        """
        
        if not index.isValid():
            return None
        
        row = index.row()
        col = index.column()
        
        # Bounds check
        if row < 0 or row >= len(self._data):
            return None
        if col < 0 or col >= len(self._data[row]):
            return None
        
        value = self._data[row][col]
        
        # DisplayRole: Text shown in cell
        if role == Qt.DisplayRole:
            return str(value)
        
        # EditRole: Value when editing
        elif role == Qt.EditRole:
            return value
        
        # BackgroundRole: Cell background color
        elif role == Qt.BackgroundRole:
            # Example: Highlight high salaries
            if col == 3 and isinstance(value, (int, float)) and value > 80000:
                return QColor(144, 238, 144)  # Light green
        
        # ForegroundRole: Text color
        elif role == Qt.ForegroundRole:
            if col == 1 and isinstance(value, int) and value < 25:
                return QColor(255, 0, 0)  # Red for age < 25
        
        # TextAlignmentRole: Text alignment
        elif role == Qt.TextAlignmentRole:
            if col in [1, 3]:  # Age and Salary columns
                return Qt.AlignRight | Qt.AlignVCenter
            return Qt.AlignLeft | Qt.AlignVCenter
        
        # ToolTipRole: Tooltip
        elif role == Qt.ToolTipRole:
            return f"Row {row}, Column {col}: {value}"
        
        return None
    
    def setData(self, index, value, role=Qt.EditRole):
        """
        Set data for a cell
        Returns True if successful, False otherwise
        """
        
        if not index.isValid():
            return False
        
        row = index.row()
        col = index.column()
        
        if row < 0 or row >= len(self._data):
            return False
        if col < 0 or col >= len(self._data[row]):
            return False
        
        if role == Qt.EditRole:
            # Validate data based on column
            if col == 1:  # Age
                try:
                    value = int(value)
                    if value < 0 or value > 120:
                        return False
                except ValueError:
                    return False
            elif col == 3:  # Salary
                try:
                    value = float(value)
                    if value < 0:
                        return False
                except ValueError:
                    return False
            
            # Set the value
            self._data[row][col] = value
            
            # Emit dataChanged signal
            # This notifies views that data has changed
            self.dataChanged.emit(index, index, [role])
            return True
        
        return False
    
    def flags(self, index):
        """
        Return item flags
        
        Flags:
        - ItemIsEnabled: Item can be interacted with
        - ItemIsSelectable: Item can be selected
        - ItemIsEditable: Item can be edited
        - ItemIsCheckable: Item has a checkbox
        - ItemIsDragEnabled: Item can be dragged
        - ItemIsDropEnabled: Item can accept drops
        """
        
        if not index.isValid():
            return Qt.ItemIsEnabled
        
        # All items are enabled, selectable, and editable
        return Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsEditable
    
    def headerData(self, section, orientation, role=Qt.DisplayRole):
        """
        Return header labels
        
        Parameters:
        - section: Column/row number
        - orientation: Horizontal (column headers) or Vertical (row headers)
        - role: DisplayRole, etc.
        """
        
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                if section < len(self._headers):
                    return self._headers[section]
                return f"Column {section}"
            else:  # Vertical (row numbers)
                return str(section + 1)
        
        return None
    
    def insertRows(self, row, count, parent=QModelIndex()):
        """
        Insert new rows
        MUST call beginInsertRows() and endInsertRows()
        """
        self.beginInsertRows(parent, row, row + count - 1)
        
        for _ in range(count):
            # Insert empty row
            empty_row = ["", 0, "", 0.0]
            self._data.insert(row, empty_row)
        
        self.endInsertRows()
        return True
    
    def removeRows(self, row, count, parent=QModelIndex()):
        """
        Remove rows
        MUST call beginRemoveRows() and endRemoveRows()
        """
        self.beginRemoveRows(parent, row, row + count - 1)
        
        for _ in range(count):
            if row < len(self._data):
                del self._data[row]
        
        self.endRemoveRows()
        return True
    
    def add_row(self, row_data):
        """Convenience method to add a row"""
        row = len(self._data)
        self.insertRows(row, 1)
        for col, value in enumerate(row_data):
            index = self.index(row, col)
            self.setData(index, value)


class CustomDelegate(QStyledItemDelegate):
    """
    QStyledItemDelegate - Custom Cell Rendering/Editing
    ====================================================
    
    Delegates control:
    - How cells are rendered (paint)
    - Which editor widget is used (createEditor)
    - How data is transferred to/from editor
    
    Override Methods:
    - createEditor(): Return custom editor widget
    - setEditorData(): Load data into editor
    - setModelData(): Save data from editor to model
    - paint(): Custom rendering (advanced)
    """
    
    def createEditor(self, parent, option, index):
        """
        Create custom editor for cell
        
        Returns:
        - QWidget: Editor widget (QLineEdit, QSpinBox, etc.)
        """
        
        col = index.column()
        
        # Age column: Use QSpinBox
        if col == 1:
            editor = QSpinBox(parent)
            editor.setRange(0, 120)
            return editor
        
        # Default: Use standard editor
        return super().createEditor(parent, option, index)
    
    def setEditorData(self, editor, index):
        """Load data from model into editor"""
        
        col = index.column()
        value = index.data(Qt.EditRole)
        
        if col == 1:  # Age column
            if isinstance(editor, QSpinBox):
                editor.setValue(int(value) if value else 0)
                return
        
        super().setEditorData(editor, index)
    
    def setModelData(self, editor, model, index):
        """Save data from editor to model"""
        
        col = index.column()
        
        if col == 1:  # Age column
            if isinstance(editor, QSpinBox):
                value = editor.value()
                model.setData(index, value, Qt.EditRole)
                return
        
        super().setModelData(editor, model, index)


class SortFilterProxyModel(QSortFilterProxyModel):
    """
    QSortFilterProxyModel - Filtering and Sorting
    ==============================================
    
    Proxy models sit between the source model and view.
    They can filter, sort, or transform data without modifying the source.
    
    Key Methods:
    - setSourceModel(model): Set the underlying model
    - setFilterKeyColumn(col): Which column to filter
    - setFilterRegularExpression(regex): Filter pattern
    - sort(column, order): Sort data
    - filterAcceptsRow(): Custom row filtering logic
    """
    
    def filterAcceptsRow(self, source_row, source_parent):
        """
        Custom filtering logic
        Return True to show row, False to hide
        """
        
        # Get filter text (set externally)
        filter_text = self.filterRegularExpression().pattern().lower()
        
        if not filter_text:
            return True  # No filter, show all
        
        # Check all columns
        for col in range(self.sourceModel().columnCount()):
            index = self.sourceModel().index(source_row, col, source_parent)
            data = str(self.sourceModel().data(index, Qt.DisplayRole)).lower()
            
            if filter_text in data:
                return True
        
        return False


class ModelViewDemo(QWidget):
    """
    Complete Model-View demonstration
    Shows how to use custom models with QTableView
    """
    
    def __init__(self):
        super().__init__()
        
        self.setWindowTitle("Model-View Demo")
        self.setGeometry(100, 100, 800, 600)
        
        # Sample data
        sample_data = [
            ["Alice Johnson", 28, "New York", 75000],
            ["Bob Smith", 35, "London", 85000],
            ["Charlie Brown", 22, "Paris", 60000],
            ["Diana Prince", 30, "Berlin", 95000],
            ["Eve Adams", 27, "Tokyo", 70000],
        ]
        
        # Create model
        self.model = TableModel(sample_data)
        
        # Create proxy model for filtering/sorting
        self.proxy_model = SortFilterProxyModel()
        self.proxy_model.setSourceModel(self.model)
        self.proxy_model.setFilterCaseSensitivity(Qt.CaseInsensitive)
        
        # Create view
        self.view = QTableView()
        self.view.setModel(self.proxy_model)  # Use proxy, not model directly
        
        # Set custom delegate
        delegate = CustomDelegate()
        self.view.setItemDelegate(delegate)
        
        # View configuration
        self.view.setSortingEnabled(True)  # Enable column sorting
        self.view.setSelectionBehavior(QTableView.SelectRows)  # Select entire rows
        self.view.setAlternatingRowColors(True)
        
        # Resize columns to content
        self.view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # Setup UI
        self.init_ui()
    
    def init_ui(self):
        """Setup user interface"""
        
        layout = QVBoxLayout()
        
        # Filter controls
        filter_layout = QHBoxLayout()
        filter_layout.addWidget(QLabel("Filter:"))
        
        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Type to filter...")
        self.filter_input.textChanged.connect(self.apply_filter)
        filter_layout.addWidget(self.filter_input)
        
        layout.addLayout(filter_layout)
        
        # Table view
        layout.addWidget(self.view)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        add_btn = QPushButton("Add Row")
        add_btn.clicked.connect(self.add_row)
        button_layout.addWidget(add_btn)
        
        remove_btn = QPushButton("Remove Selected")
        remove_btn.clicked.connect(self.remove_selected)
        button_layout.addWidget(remove_btn)
        
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def apply_filter(self, text):
        """Apply filter to proxy model"""
        self.proxy_model.setFilterRegularExpression(text)
    
    def add_row(self):
        """Add new row to model"""
        new_row = ["New Person", 25, "City", 50000]
        self.model.add_row(new_row)
    
    def remove_selected(self):
        """Remove selected rows"""
        # Get selected rows
        selection = self.view.selectionModel().selectedRows()
        
        # Convert proxy indices to source indices
        source_rows = []
        for index in selection:
            source_index = self.proxy_model.mapToSource(index)
            source_rows.append(source_index.row())
        
        # Remove in reverse order (avoid index shifting)
        for row in sorted(source_rows, reverse=True):
            self.model.removeRows(row, 1)


"""
MODEL-VIEW USAGE PATTERNS
==========================

1. SIMPLE TABLE VIEW
--------------------
model = TableModel(data)
view = QTableView()
view.setModel(model)


2. WITH FILTERING
-----------------
model = TableModel(data)
proxy = QSortFilterProxyModel()
proxy.setSourceModel(model)
view = QTableView()
view.setModel(proxy)

# Filter by text
proxy.setFilterRegularExpression("search_text")
proxy.setFilterKeyColumn(0)  # Filter column 0


3. WITH SORTING
---------------
view.setSortingEnabled(True)
view.sortByColumn(0, Qt.AscendingOrder)


4. CUSTOM DELEGATE
------------------
delegate = CustomDelegate()
view.setItemDelegate(delegate)

# Or per-column:
view.setItemDelegateForColumn(1, delegate)


5. GETTING DATA FROM VIEW
-------------------------
# Get selected rows
selection = view.selectionModel().selectedRows()
for index in selection:
    row = index.row()
    data = model.data(model.index(row, 0))


6. UPDATING MODEL
-----------------
# Add row
model.insertRows(position, 1)

# Remove row
model.removeRows(position, 1)

# Modify data
index = model.index(row, col)
model.setData(index, new_value)


ADVANTAGES OF MODEL-VIEW
=========================

✅ Separation of data and presentation
✅ One model, multiple views
✅ Automatic updates when data changes
✅ Better performance (only visible cells are rendered)
✅ Built-in sorting and filtering
✅ Easier to test (test model separately from UI)


WHEN TO USE MODEL-VIEW
=======================

✅ Use for: Large datasets (1000+ rows)
✅ Use for: Complex data structures
✅ Use for: Multiple views of same data
✅ Use for: Advanced features (sorting, filtering, custom rendering)

❌ Don't use for: Simple lists (use QListWidget)
❌ Don't use for: Small tables (use QTableWidget)
❌ Don't use for: One-time display


COMMON MISTAKES
===============

❌ Forgetting to call beginInsertRows()/endInsertRows()
❌ Not emitting dataChanged signal
❌ Returning wrong type from data()
❌ Infinite recursion in data() or setData()
❌ Forgetting to map proxy indices to source indices


INTERVIEW QUESTIONS
===================

Q: What's the difference between QTableWidget and QTableView?
A: QTableWidget stores data internally (simpler, less flexible).
   QTableView uses a separate model (more flexible, better performance).

Q: What are data roles in Qt models?
A: Roles specify what type of data to return (display text, background color, tooltip, etc.)

Q: When should you use a proxy model?
A: When you need filtering, sorting, or data transformation without modifying the source model.

Q: What's the purpose of beginInsertRows()/endInsertRows()?
A: They notify views that rows are being added, so views can update correctly.
"""