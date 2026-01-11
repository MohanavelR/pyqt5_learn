# ============================================
# QtWidgets - UI Components
# ============================================
from PyQt5.QtWidgets import (
    # Core Application Components
    QApplication,          # Main application object - REQUIRED for every PyQt5 GUI app
    QMainWindow,           # Main window with menubar/toolbar/statusbar - Use for primary app window
    QWidget,               # Base class for all UI components - Use as container or base class
    QDialog,               # Dialog window - Use for popup windows, settings, forms
    
    # Buttons
    QPushButton,           # Standard clickable button - Use for actions, submits, triggers
    QRadioButton,          # Radio button for exclusive choices - Use for "select one" options
    QCheckBox,             # Checkbox for toggles - Use for on/off, enable/disable options
    QToolButton,           # Toolbar button with icon - Use in toolbars for quick actions
    QCommandLinkButton,    # Vista-style command link - Use for primary/secondary choices with descriptions
    
    # Text Input Widgets
    QLineEdit,             # Single line text input - Use for names, emails, passwords, short text
    QTextEdit,             # Rich text multi-line editor - Use for formatted text, HTML content
    QPlainTextEdit,        # Plain text editor (faster) - Use for code, logs, large plain text
    
    # Number Input Widgets
    QSpinBox,              # Integer input with up/down arrows - Use for counts, quantities, integers
    QDoubleSpinBox,        # Decimal number input - Use for prices, percentages, decimals
    QSlider,               # Draggable slider - Use for volume, brightness, ranges
    QDial,                 # Circular dial control - Use for rotation, angular values
    
    # Selection Widgets
    QComboBox,             # Dropdown selection list - Use for selecting from predefined options
    QFontComboBox,         # Font selector dropdown - Use for font selection in editors
    
    # Date/Time Widgets
    QDateEdit,             # Date input with calendar - Use for birthdays, deadlines, dates
    QTimeEdit,             # Time input - Use for appointment times, schedules
    QDateTimeEdit,         # Combined date and time - Use for timestamps, datetime entries
    QCalendarWidget,       # Visual calendar display - Use for date picking with visual calendar
    
    # Display Widgets
    QLabel,                # Display text or images - Use for static text, icons, images
    QLCDNumber,            # LCD-style number display - Use for timers, counters, digital displays
    QProgressBar,          # Progress indicator - Use for loading, processing status
    QTextBrowser,          # Read-only rich text display - Use for help text, documentation
    
    # Container Widgets
    QGroupBox,             # Box with title border - Use to group related controls visually
    QScrollArea,           # Scrollable container - Use when content is larger than display area
    QToolBox,              # Accordion-style stacked pages - Use for categorized tool palettes
    QTabWidget,            # Tabbed pages container - Use for multiple pages/sections
    QStackedWidget,        # Stacked pages (one visible) - Use for wizards, multi-step forms
    QSplitter,             # Adjustable divider between widgets - Use for resizable panels
    QMdiArea,              # Multiple document interface - Use for multi-window document apps
    QDockWidget,           # Dockable panel - Use for tool palettes, property panels
    QFrame,                # Frame with visual borders - Use for visual separation, grouping
    
    # Layout Managers
    QVBoxLayout,           # Vertical stacking - Use to arrange widgets top-to-bottom
    QHBoxLayout,           # Horizontal arrangement - Use to arrange widgets left-to-right
    QGridLayout,           # Grid-based layout - Use for table-like arrangements
    QFormLayout,           # Label-field pairs - Use for forms with labels and inputs
    QStackedLayout,        # Stacked pages layout - Use with QStackedWidget
    QSpacerItem,           # Empty space in layouts - Use to add spacing between widgets
    QSizePolicy,           # Widget size behavior - Use to control how widgets resize
    
    # List/Tree/Table Widgets (Simple)
    QListWidget,           # Simple list with items - Use for todo lists, file lists
    QListWidgetItem,       # Item in QListWidget - Use to add items to lists
    QTreeWidget,           # Tree/hierarchy view - Use for file trees, nested categories
    QTreeWidgetItem,       # Item in QTreeWidget - Use to add tree nodes
    QTableWidget,          # Simple table grid - Use for spreadsheet-like data
    QTableWidgetItem,      # Cell in QTableWidget - Use to add data to table cells
    
    # Model-View Components (Advanced)
    QListView,             # List with model-view - Use for large lists with custom models
    QTreeView,             # Tree with model-view - Use for file systems, hierarchical data
    QTableView,            # Table with model-view - Use for database tables, large datasets
    QColumnView,           # Column-based view (Mac-style) - Use for hierarchical browsing
    QHeaderView,           # Header for tables/trees - Use for column headers
    QAbstractItemView,     # Base for item views - Use as base class for custom views
    QItemDelegate,         # Custom item rendering - Use to customize item appearance
    QStyledItemDelegate,   # Styled item delegate - Use for custom editors in views
    QDataWidgetMapper,     # Map model data to widgets - Use to bind database rows to form fields
    
    # Graphics View Framework
    QGraphicsView,         # Viewport for 2D graphics - Use for custom 2D graphics, diagrams
    QGraphicsScene,        # Container for graphics items - Use to manage 2D graphics objects
    QGraphicsItem,         # Base graphics item - Use as base for custom shapes
    QGraphicsRectItem,     # Rectangle shape - Use for boxes, highlights
    QGraphicsEllipseItem,  # Circle/ellipse shape - Use for circular objects
    QGraphicsLineItem,     # Line shape - Use for connections, arrows
    QGraphicsTextItem,     # Text in graphics scene - Use for labels on diagrams
    QGraphicsPixmapItem,   # Image in graphics scene - Use for icons, sprites
    QGraphicsPolygonItem,  # Polygon shape - Use for custom shapes
    QGraphicsPathItem,     # Complex path shape - Use for curves, complex drawings
    QGraphicsItemGroup,    # Group of items - Use to move multiple items together
    QGraphicsProxyWidget,  # Widget in graphics scene - Use to embed widgets in 2D scene
    
    # Menus and Toolbars
    QMenuBar,              # Top menu bar - Use for File, Edit, View menus
    QMenu,                 # Dropdown menu - Use for context menus, submenus
    QAction,               # Menu/toolbar action - Use for menu items, toolbar buttons
    QToolBar,              # Toolbar with actions - Use for quick access buttons
    QStatusBar,            # Bottom status bar - Use for status messages, progress
    QWidgetAction,         # Widget in menu/toolbar - Use to embed widgets in menus
    QActionGroup,          # Group of mutually exclusive actions - Use for radio-like menu items
    
    # Dialog Windows
    QMessageBox,           # Alert/confirm dialog - Use for warnings, errors, confirmations
    QInputDialog,          # Input prompt dialog - Use to get simple user input
    QFileDialog,           # File open/save dialog - Use for file/folder selection
    QColorDialog,          # Color picker dialog - Use for color selection
    QFontDialog,           # Font selection dialog - Use for font choosing
    QProgressDialog,       # Progress dialog - Use for long operations with cancel option
    QErrorMessage,         # Error message dialog - Use for error reporting
    QPrintDialog,          # Print dialog - Use for printing documents
    QPrintPreviewDialog,   # Print preview - Use to preview before printing
    QPageSetupDialog,      # Page setup for printing - Use to configure page layout
    QWizard,               # Multi-step wizard - Use for guided setup processes
    QWizardPage,           # Page in wizard - Use for each step in wizard
    
    # File System Models
    QFileSystemModel,      # File system model - Use to display files/folders in views
    QDirModel,             # Directory model (deprecated) - Use QFileSystemModel instead
    
    # Utility Widgets
    QScrollBar,            # Scroll bar - Use for custom scrolling
    QSizeGrip,             # Resize corner grip - Use for resizable dialogs
    QRubberBand,           # Selection rectangle - Use for drag selection
    QButtonGroup,          # Group radio buttons - Use to manage exclusive button groups
    QUndoView,             # Undo/redo list view - Use to show undo history
    QCompleter,            # Auto-completion - Use for search boxes, address bars
    QSystemTrayIcon,       # System tray icon - Use for background apps in system tray
    QShortcut,             # Keyboard shortcut - Use for keyboard commands
    QKeySequenceEdit,      # Shortcut key editor - Use for customizable hotkeys
    
    # Desktop and Style
    QDesktopWidget,        # Desktop screen info - Use to get screen size, multi-monitor
    QStyle,                # Widget styling - Use to customize widget appearance
    QStyleFactory,         # Create styles - Use to apply different UI styles
    QStyleOption,          # Style parameters - Use for custom painting
    QStylePainter,         # Style-aware painting - Use to paint like native widgets
    
    # Gestures
    QGesture,              # Base gesture class - Use for touch gestures
    QSwipeGesture,         # Swipe gesture - Use for swipe detection on touch screens
    QPinchGesture,         # Pinch gesture - Use for zoom on touch screens
    QPanGesture,           # Pan gesture - Use for dragging on touch screens
    QTapGesture,           # Tap gesture - Use for tap detection
    QTapAndHoldGesture,    # Long press - Use for context menus on touch
    
    # Scrolling
    QScroller,             # Kinetic scrolling - Use for smooth touch scrolling
    
    # Layout Base
    QLayout,               # Base layout class - Use as base for custom layouts
)

# ============================================
# QtCore - Core Non-GUI Functionality
# ============================================
from PyQt5.QtCore import (
    # Constants and Enums
    Qt,                    # Qt namespace with constants - Use for alignment, keys, modifiers
    
    # Time and Date
    QTimer,                # Timer for periodic events - Use for animations, auto-save, polling
    QTime,                 # Time (hours, minutes, seconds) - Use for time calculations
    QDate,                 # Date (year, month, day) - Use for date calculations
    QDateTime,             # Combined date and time - Use for timestamps
    QElapsedTimer,         # Measure elapsed time - Use for performance timing
    QDeadlineTimer,        # Deadline timer - Use for timeout operations
    QTimeZone,             # Time zone handling - Use for timezone conversions
    QCalendar,             # Calendar system - Use for different calendar types
    
    # Geometry and Coordinates
    QSize,                 # Width and height - Use for widget sizes
    QSizeF,                # Floating point size - Use for precise sizing
    QPoint,                # X, Y coordinates - Use for positions
    QPointF,               # Floating point coordinates - Use for precise positions
    QRect,                 # Rectangle (x, y, width, height) - Use for widget bounds
    QRectF,                # Floating point rectangle - Use for precise bounds
    QLine,                 # Line between two points - Use for line geometry
    QLineF,                # Floating point line - Use for precise lines
    QMargins,              # Margins (left, top, right, bottom) - Use for spacing
    QMarginsF,             # Floating point margins - Use for precise margins
    
    # File and Directory Operations
    QFile,                 # File operations - Use for reading/writing files
    QDir,                  # Directory operations - Use for folder navigation
    QFileInfo,             # File information - Use to get file size, dates, permissions
    QFileSystemWatcher,    # Monitor file changes - Use to watch files/folders for changes
    QTemporaryFile,        # Temporary file - Use for temp files that auto-delete
    QTemporaryDir,         # Temporary directory - Use for temp folders
    QSaveFile,             # Safe file writing - Use to prevent file corruption
    QIODevice,             # I/O device base - Use as base for custom I/O
    QTextStream,           # Text file stream - Use for reading/writing text files
    QDataStream,           # Binary data stream - Use for binary file operations
    QResource,             # Embedded resource system - Use for compiled-in resources
    
    # Threading and Processes
    QThread,               # Background thread - Use for long operations without freezing UI
    QThreadPool,           # Thread pool - Use to manage multiple threads efficiently
    QRunnable,             # Task for thread pool - Use for parallel tasks
    QProcess,              # External process - Use to run other programs
    QMutex,                # Thread lock - Use to protect shared data between threads
    QSemaphore,            # Thread semaphore - Use to limit resource access
    QWaitCondition,        # Thread wait condition - Use for thread synchronization
    QReadWriteLock,        # Reader-writer lock - Use for read-heavy thread safety
    
    # Object System
    QObject,               # Base object with signals/slots - Use as base for signal/slot classes
    pyqtSignal,            # Define custom signals - Use to create event notifications
    pyqtSlot,              # Define slots - Use to mark methods as slots
    QSignalMapper,         # Map signals to parameters - Use to connect multiple signals
    QSignalBlocker,        # Temporarily block signals - Use to prevent signal loops
    
    # Meta-Object System
    QMetaObject,           # Object metadata - Use for introspection
    QMetaMethod,           # Method metadata - Use to invoke methods by name
    QMetaProperty,         # Property metadata - Use to access properties dynamically
    QMetaEnum,             # Enum metadata - Use to work with enums
    QMetaClassInfo,        # Class metadata - Use for class information
    
    # Data Models
    QAbstractItemModel,    # Base model class - Use to create custom data models
    QAbstractTableModel,   # Base table model - Use for custom table data
    QAbstractListModel,    # Base list model - Use for custom list data
    QStandardItemModel,    # Standard item model - Use for simple data trees
    QStandardItem,         # Item in standard model - Use for tree/table items
    QStringListModel,      # String list model - Use for simple string lists
    QSortFilterProxyModel, # Filter/sort proxy - Use to filter/sort models
    QIdentityProxyModel,   # Pass-through proxy - Use as base for custom proxies
    QModelIndex,           # Index in model - Use to reference model items
    QPersistentModelIndex, # Persistent index - Use when model structure changes
    QItemSelection,        # Selected items - Use to work with selections
    QItemSelectionModel,   # Selection manager - Use to manage item selection
    QItemSelectionRange,   # Selection range - Use for contiguous selections
    
    # Animation
    QPropertyAnimation,    # Animate widget properties - Use for smooth transitions
    QAbstractAnimation,    # Base animation class - Use for custom animations
    QAnimationGroup,       # Group animations - Use to manage multiple animations
    QParallelAnimationGroup,  # Run animations simultaneously - Use for parallel effects
    QSequentialAnimationGroup, # Run animations in sequence - Use for step-by-step effects
    QPauseAnimation,       # Pause in animation - Use for delays in sequences
    QVariantAnimation,     # Animate QVariant values - Use for custom value animations
    QEasingCurve,          # Animation easing - Use for acceleration/deceleration curves
    
    # State Machine
    QStateMachine,         # State machine - Use for complex state management
    QState,                # State in machine - Use for each state
    QFinalState,           # Final state - Use to end state machine
    QHistoryState,         # History state - Use to return to previous state
    QSignalTransition,     # Transition on signal - Use to change state on events
    QEventTransition,      # Transition on event - Use for event-driven states
    
    # Settings and Configuration
    QSettings,             # Application settings - Use to save/load user preferences
    QCommandLineParser,    # Parse command line - Use for CLI arguments
    QCommandLineOption,    # Command line option - Use to define CLI flags
    
    # URL and Web
    QUrl,                  # URL handling - Use for web URLs, file URLs
    QUrlQuery,             # URL query string - Use for URL parameters
    
    # Data Types
    QVariant,              # Generic data type - Use for flexible data storage
    QByteArray,            # Byte array - Use for binary data
    QUuid,                 # Unique identifier - Use for generating unique IDs
    
    # JSON
    QJsonDocument,         # JSON document - Use to read/write JSON
    QJsonObject,           # JSON object - Use for JSON dictionaries
    QJsonArray,            # JSON array - Use for JSON lists
    QJsonValue,            # JSON value - Use for JSON data types
    
    # XML
    QXmlStreamReader,      # Read XML streams - Use to parse XML
    QXmlStreamWriter,      # Write XML streams - Use to generate XML
    
    # Regular Expressions
    QRegExp,               # Regular expression (old) - Use for pattern matching (deprecated)
    QRegularExpression,    # Regular expression (new) - Use for modern regex
    QRegularExpressionMatch, # Regex match result - Use to access match groups
    
    # Localization
    QLocale,               # Locale information - Use for number/date formatting
    QTranslator,           # Translation - Use for multi-language support
    QTextCodec,            # Text encoding - Use for character encoding conversion
    QTextEncoder,          # Text encoder - Use to encode text
    QTextDecoder,          # Text decoder - Use to decode text
    
    # MIME and Drag-Drop
    QMimeData,             # MIME data for drag-drop - Use for drag-drop operations
    
    # Events
    QEvent,                # Base event class - Use for custom events
    QTimerEvent,           # Timer event - Use with QObject timers
    QChildEvent,           # Child widget event - Use to monitor child changes
    QDynamicPropertyChangeEvent, # Property change - Use to monitor property changes
    
    # System Information
    QSysInfo,              # System information - Use to get OS, CPU info
    QStorageInfo,          # Storage information - Use to get disk space
    QOperatingSystemVersion, # OS version - Use to check OS version
    QVersionNumber,        # Version number - Use to compare versions
    
    # Library and Plugins
    QLibrary,              # Shared library - Use to load DLL/SO files
    QPluginLoader,         # Plugin loader - Use to load Qt plugins
    
    # Application
    QCoreApplication,      # Non-GUI application - Use for command-line apps
    QEventLoop,            # Event loop - Use for custom event processing
    QAbstractEventDispatcher, # Event dispatcher - Use for low-level event handling
    
    # Lock and File Safety
    QLockFile,             # Lock file - Use to prevent multiple instances
    
    # Random and Crypto
    QRandomGenerator,      # Random numbers - Use for random generation
    QCryptographicHash,    # Cryptographic hash - Use for MD5, SHA hashing
    QMessageAuthenticationCode, # HMAC - Use for message authentication
    
    # Collation
    QCollator,             # String sorting - Use for locale-aware string sorting
)

# ============================================
# QtGui - Graphics, Painting, Input Events
# ============================================
from PyQt5.QtGui import (
    # Images and Pixmaps
    QIcon,                 # Icons for buttons/windows - Use for UI icons
    QPixmap,               # Raster images - Use to display images
    QImage,                # Image manipulation - Use for image processing
    QBitmap,               # Monochrome pixmap - Use for masks
    QMovie,                # Animated GIF - Use for animated images
    QPicture,              # Recording painter commands - Use to save/replay drawings
    
    # Drawing and Painting
    QPainter,              # Draw on widgets - Use for custom painting
    QPen,                  # Line drawing style - Use to set line color, width
    QBrush,                # Fill style - Use to set fill color, pattern
    QColor,                # Color RGB/HSV - Use for colors
    QPainterPath,          # Complex shape path - Use for curves, complex shapes
    QPolygon,              # Polygon shape - Use for multi-point shapes
    QPolygonF,             # Floating point polygon - Use for precise polygons
    QRegion,               # Clipping region - Use for complex clipping
    
    # Gradients
    QGradient,             # Base gradient - Use for gradient fills
    QLinearGradient,       # Linear color gradient - Use for straight gradients
    QRadialGradient,       # Radial gradient - Use for circular gradients
    QConicalGradient,      # Conical gradient - Use for cone-shaped gradients
    
    # Transformations
    QTransform,            # 2D transformation - Use for rotation, scaling, translation
    QMatrix,               # 2D matrix (deprecated) - Use QTransform instead
    QMatrix4x4,            # 4x4 matrix for 3D - Use for 3D transformations
    QVector2D,             # 2D vector - Use for 2D math
    QVector3D,             # 3D vector - Use for 3D math
    QVector4D,             # 4D vector - Use for advanced 3D
    QQuaternion,           # Rotation quaternion - Use for 3D rotations
    
    # Fonts and Text
    QFont,                 # Font specification - Use to set font family, size
    QFontMetrics,          # Font measurements - Use to measure text size
    QFontInfo,             # Font information - Use to get actual font used
    QFontDatabase,         # Available fonts - Use to list/load fonts
    QRawFont,              # Low-level font access - Use for advanced text rendering
    QGlyphRun,             # Text glyph run - Use for custom text rendering
    QStaticText,           # Optimized text - Use for text drawn repeatedly
    
    # Text Documents and Formatting
    QTextDocument,         # Rich text document - Use for HTML/rich text
    QTextCursor,           # Text editing cursor - Use to edit text documents
    QTextCharFormat,       # Character formatting - Use for text color, font in documents
    QTextBlockFormat,      # Paragraph formatting - Use for paragraph styling
    QTextFormat,           # Base text format - Use as base for formatting
    QTextFrameFormat,      # Frame formatting - Use for document frames
    QTextTableFormat,      # Table formatting - Use for tables in documents
    QTextListFormat,       # List formatting - Use for bullet/numbered lists
    QTextImageFormat,      # Image in document - Use to embed images
    QTextLength,           # Text length - Use for width/height in documents
    QTextOption,           # Text rendering options - Use for text alignment, wrapping
    QTextLayout,           # Text layout - Use for custom text layout
    QTextLine,             # Line in layout - Use for line-by-line text
    QTextFragment,         # Text fragment - Use for text portions
    QTextFrame,            # Frame in document - Use for document sections
    QTextTable,            # Table in document - Use for tables
    QTextList,             # List in document - Use for bullet points
    QTextBlock,            # Paragraph block - Use for paragraph access
    QSyntaxHighlighter,    # Syntax highlighting - Use for code editors
    
    # Input Events
    QMouseEvent,           # Mouse event - Use to handle clicks, movement
    QKeyEvent,             # Keyboard event - Use to handle key presses
    QPaintEvent,           # Paint event - Use in paintEvent() to draw
    QResizeEvent,          # Resize event - Use when widget is resized
    QCloseEvent,           # Close event - Use to handle window closing
    QShowEvent,            # Show event - Use when widget is shown
    QHideEvent,            # Hide event - Use when widget is hidden
    QMoveEvent,            # Move event - Use when widget moves
    QFocusEvent,           # Focus event - Use when widget gains/loses focus
    QEnterEvent,           # Mouse enter event - Use when mouse enters widget
    QHoverEvent,           # Mouse hover event - Use for hover effects
    QWheelEvent,           # Mouse wheel event - Use for scrolling, zooming
    QTabletEvent,          # Graphics tablet event - Use for pen tablets
    QTouchEvent,           # Touch event - Use for touch screens
    QInputEvent,           # Base input event - Use as base for custom events
    QContextMenuEvent,     # Context menu event - Use for right-click menus
    QActionEvent,          # Action event - Use when actions change
    QFileOpenEvent,        # File open event - Use when OS opens file with app
    QHelpEvent,            # Help event - Use for "What's This" help
    QStatusTipEvent,       # Status tip event - Use for status bar messages
    QWhatsThisClickedEvent,# What's This clicked - Use for help links
    QWindowStateChangeEvent, # Window state change - Use for minimize/maximize
    QIconDragEvent,        # Icon drag event - Use for icon dragging
    QInputMethodEvent,     # Input method event - Use for IME input
    QInputMethodQueryEvent,# Input method query - Use for IME queries
    
    # Clipboard and Drag-Drop
    QClipboard,            # System clipboard - Use for copy/paste
    QDrag,                 # Drag operation - Use to start drag-drop
    QDragEnterEvent,       # Drag enter event - Use when drag enters widget
    QDropEvent,            # Drop event - Use when drop occurs
    
    # Cursor
    QCursor,               # Mouse cursor - Use to change cursor shape
    
    # Keyboard
    QKeySequence,          # Keyboard shortcut - Use for hotkeys
    
    # Validation
    QValidator,            # Input validator base - Use to validate input
    QIntValidator,         # Integer validator - Use to restrict to integers
    QDoubleValidator,      # Double validator - Use to restrict to decimals
    QRegExpValidator,      # Regex validator - Use for pattern validation
    
    # Window and Screen
    QWindow,               # Native window - Use for low-level window access
    QScreen,               # Screen information - Use to get screen size, DPI
    QSurface,              # Rendering surface - Use for OpenGL rendering
    QSurfaceFormat,        # Surface format - Use to configure rendering
    
    # OpenGL (if available)
    QOpenGLContext,        # OpenGL context - Use for OpenGL rendering
    QOpenGLContextGroup,   # OpenGL context group - Use to share GL resources
    
    # Session Management
    QSessionManager,       # Session manager - Use for session save/restore
    
    # Input Method
    QInputMethod,          # Input method - Use for virtual keyboards, IME
    
    # Accessibility
    QAccessible,           # Accessibility - Use for screen readers
    QAccessibleInterface,  # Accessible interface - Use to make custom widgets accessible
    
    # Printing and PDF
    QPageSize,             # Page size - Use for paper sizes
    QPageLayout,           # Page layout - Use for page setup
    QPdfWriter,            # PDF writer - Use to create PDFs
    QPaintDevice,          # Paint device base - Use as base for custom paint devices
    QPaintEngine,          # Paint engine - Use for custom rendering
    QPaintEngineState,     # Paint engine state - Use for paint engine info
    
    # Palette
    QPalette,              # Widget color palette - Use to customize widget colors
    
    # Icon Engine
    QIconEngine,           # Icon engine - Use for custom icon rendering
    
    # Standard Item (sometimes in QtGui)
    QStandardItem,         # Standard item - Use for tree/table items (may be in QtCore)
    QStandardItemModel,    # Standard model - Use for simple models (may be in QtCore)
)

# ============================================
# QtMultimedia - Audio and Video
# ============================================
from PyQt5.QtMultimedia import (
    # Media Playback
    QMediaPlayer,          # Audio/video player - Use to play media files
    QMediaContent,         # Media source - Use to specify media URL/file
    QMediaPlaylist,        # Media playlist - Use for multiple media files
    QSound,                # Simple sound playback - Use for simple WAV sounds
    
    # Audio
    QAudioOutput,          # Audio output device - Use for audio playback
    QAudioInput,           # Audio input device - Use for microphone recording
    QAudioFormat,          # Audio format - Use to specify sample rate, channels
    QAudioDeviceInfo,      # Audio device info - Use to list audio devices
    QAudioRecorder,        # Audio recorder - Use to record audio
    
    # Video
    QCamera,               # Camera device - Use to access webcam
    QCameraInfo,           # Camera information - Use to list cameras
    QCameraImageCapture,   # Image capture - Use to take photos
    QVideoFrame,           # Video frame - Use to process video frames
    QAbstractVideoSurface, # Video surface - Use for custom video rendering
    QVideoSurfaceFormat,   # Video format - Use to specify video format
    
    # Recording
    QMediaRecorder,        # Media recorder - Use to record audio/video
    
    # Probes
    QAudioProbe,           # Audio probe - Use to analyze audio
    QVideoProbe,           # Video probe - Use to analyze video
)

# ============================================
# QtMultimediaWidgets - Multimedia UI
# ============================================
from PyQt5.QtMultimediaWidgets import (
    QVideoWidget,          # Video display widget - Use to display video in UI
)

# ============================================
# QtNetwork - Network Operations
# ============================================
from PyQt5.QtNetwork import (
    # HTTP/Web
    QNetworkAccessManager, # HTTP requests - Use for web API calls, downloads
    QNetworkRequest,       # HTTP request - Use to specify URL, headers
    QNetworkReply,         # HTTP response - Use to read response data
    QNetworkDiskCache,     # HTTP cache - Use to cache web content
    QHttpMultiPart,        # Multipart form data - Use for file uploads
    QHttpPart,             # HTTP part - Use for multipart sections
    QAuthenticator,        # HTTP authentication - Use for basic auth
    
    # Cookies
    QNetworkCookie,        # HTTP cookie - Use to create/read cookies
    QNetworkCookieJar,     # Cookie storage - Use to manage cookies
    
    # Sockets
    QTcpSocket,            # TCP socket - Use for TCP client connections
    QUdpSocket,            # UDP socket - Use for UDP communication
    QTcpServer,            # TCP server - Use to listen for TCP connections
    QLocalSocket,          # Local IPC socket - Use for inter-process communication
    QLocalServer,          # Local IPC server - Use for IPC server
    
    # SSL/TLS
    QSslSocket,            # SSL/TLS socket - Use for secure connections
    QSslConfiguration,     # SSL configuration - Use to configure SSL
    QSslCertificate,       # SSL certificate - Use to work with certificates
    QSslKey,               # SSL private key - Use for SSL keys
    QSslError,             # SSL error - Use to handle SSL errors
    
    # Network Information
    QHostAddress,          # IP address - Use for IP addressing
    QHostInfo,             # Host DNS lookup - Use to resolve hostnames
    QNetworkInterface,     # Network interface - Use to list network adapters
    QNetworkAddressEntry,  # IP address entry - Use for interface addresses
    
    # Proxy
    QNetworkProxy,         # Network proxy - Use to configure proxy
    QNetworkProxyFactory,  # Proxy factory - Use for automatic proxy
    QNetworkProxyQuery,    # Proxy query - Use to query proxy settings
    
    # Network Configuration
    QNetworkConfiguration, # Network config - Use for network profiles
    QNetworkConfigurationManager, # Config manager - Use to monitor network
    QNetworkSession,       # Network session - Use for session management
)

# ============================================
# QtWebEngineWidgets - Web Browser (Chromium)
# ============================================
from PyQt5.QtWebEngineWidgets import (
    QWebEngineView,        # Web browser widget - Use to embed browser in app
    QWebEnginePage,        # Web page - Use to control page behavior
    QWebEngineSettings,    # Browser settings - Use to configure browser
    QWebEngineProfile,    # Browser profile - Use for cookies, 
    QWebEngineScript,      # JavaScript injection - Use to inject JS code
QWebEngineHistory,     # Browsing history - Use to access history
QWebEngineHistoryItem, # History entry - Use to access history items
QWebEngineCookieStore, # Cookie management - Use to manage browser cookies
)
# ============================================
QtChart - Charts and Graphs
# ============================================
from PyQt5.QtChart import (
# Chart Container
QChart,                # Chart container - Use to create charts
QChartView,            # Chart view widget - Use to display charts in UI
# Series Types
QLineSeries,           # Line chart - Use for line graphs
QSplineSeries,         # Smooth line chart - Use for curved lines
QAreaSeries,           # Area chart - Use for filled area graphs
QScatterSeries,        # Scatter plot - Use for point data
QBarSeries,            # Bar chart - Use for vertical bars
QStackedBarSeries,     # Stacked bars - Use for stacked bar charts
QPercentBarSeries,     # Percentage bars - Use for 100% stacked bars
QHorizontalBarSeries,  # Horizontal bars - Use for horizontal bar charts
QHorizontalStackedBarSeries, # H. stacked - Use for horizontal stacked bars
QHorizontalPercentBarSeries, # H. percent - Use for horizontal percent bars
QPieSeries,            # Pie chart - Use for pie charts
QBoxPlotSeries,        # Box plot - Use for statistical box plots
QCandlestickSeries,    # Candlestick - Use for financial charts

# Data Components
QBarSet,               # Bar data - Use to add data to bar charts
QBoxSet,               # Box plot data - Use for box plot statistics
QCandlestickSet,       # Candlestick data - Use for OHLC data
QPieSlice,             # Pie slice - Use to customize pie slices

# Axes
QValueAxis,            # Numeric axis - Use for number scales
QCategoryAxis,         # Category axis - Use for text labels
QBarCategoryAxis,      # Bar category - Use for bar chart categories
QDateTimeAxis,         # DateTime axis - Use for time series
QLogValueAxis,         # Log axis - Use for logarithmic scales

# Legend
QLegend,               # Chart legend - Use to show legend
QLegendMarker,         # Legend marker - Use to customize legend items
)
# ============================================
# QtSvg - SVG Graphics
# ============================================
from PyQt5.QtSvg import (
QSvgWidget,            # SVG display widget - Use to display SVG files
QSvgRenderer,          # SVG renderer - Use to render SVG to painter
QGraphicsSvgItem,      # SVG in graphics scene - Use SVG in QGraphicsScene
)
# ============================================
# QtPrintSupport - Printing
# ============================================
from PyQt5.QtPrintSupport import (
QPrinter,              # Printer device - Use to print documents
QPrintEngine,          # Print engine - Use for custom printing
QPrintPreviewWidget,   # Print preview - Use to preview before printing
QPageSetupDialog,      # Page setup - Use for page configuration
QPrintDialog,          # Print dialog - Use to select printer
QPrintPreviewDialog,   # Preview dialog - Use for print preview window
)
# ============================================
# QtSql - Database Access
# ============================================
from PyQt5.QtSql import (
# Database Connection
QSqlDatabase,          # Database connection - Use to connect to SQL databases
QSqlQuery,             # SQL query - Use to execute SQL statements
# Models for Database
QSqlTableModel,        # Table model - Use to display/edit database tables
QSqlQueryModel,        # Query model - Use to display query results
QSqlRelationalTableModel, # Relational model - Use for foreign key relations

# Data Components
QSqlRecord,            # Database record - Use to access row data
QSqlField,             # Database field - Use to access column data
QSqlIndex,             # Table index - Use for database indexes
QSqlRelation,          # Table relation - Use to define foreign keys

# Error Handling
QSqlError,             # SQL error - Use to handle database errors

# Driver and Results
QSqlDriver,            # Database driver - Use for driver-specific features
QSqlResult,            # Query result - Use for low-level result access

# Delegate
QSqlRelationalDelegate,# Relational delegate - Use for combo boxes in tables
)
# ============================================
# QtXml - XML DOM (Deprecated - use QtCore)
# ============================================
from PyQt5.QtXml import (
QDomDocument,          # XML DOM document - Use to parse/create XML (deprecated)
QDomElement,           # XML element - Use to work with XML tags
QDomNode,              # XML node - Use for XML tree navigation
QDomAttr,              # XML attribute - Use for tag attributes
QDomText,              # XML text - Use for text content
QDomComment,           # XML comment - Use for XML comments
QDomCDATASection,      # XML CDATA - Use for CDATA sections
QDomProcessingInstruction, # XML PI - Use for processing instructions
QDomEntityReference,   # XML entity - Use for entity references
QDomDocumentFragment,  # XML fragment - Use for document fragments
QDomNodeList,          # XML node list - Use for node collections
QDomNamedNodeMap,      # Named node map - Use for attribute maps
)
# ============================================
# QtBluetooth - Bluetooth Communication
# ============================================
from PyQt5.QtBluetooth import (
# Device Discovery
QBluetoothDeviceDiscoveryAgent, # Find devices - Use to scan for Bluetooth devices
QBluetoothDeviceInfo,  # Device info - Use to get device details
# Service Discovery
QBluetoothServiceDiscoveryAgent, # Find services - Use to discover device services
QBluetoothServiceInfo, # Service info - Use to get service details

# Communication
QBluetoothSocket,      # Bluetooth socket - Use for Bluetooth communication
QBluetoothServer,      # Bluetooth server - Use to accept connections

# Local Device
QBluetoothLocalDevice, # Local adapter - Use to control Bluetooth adapter

# Identifiers
QBluetoothAddress,     # BT address - Use for device addresses
QBluetoothUuid,        # BT UUID - Use for service UUIDs
)
# ============================================
# QtPositioning - GPS and Location
# ============================================
from PyQt5.QtPositioning import (
# Position
QGeoPositionInfo,      # Position data - Use to get GPS coordinates
QGeoPositionInfoSource,# Position source - Use to access GPS
QGeoCoordinate,        # Lat/Lon coordinate - Use for geographic coordinates
# Address
QGeoAddress,           # Street address - Use for address information
QGeoLocation,          # Location with address - Use for complete location data

# Monitoring
QGeoAreaMonitorSource, # Area monitoring - Use for geofencing

# Geographic Shapes
QGeoCircle,            # Circular area - Use for circular geofences
QGeoRectangle,         # Rectangular area - Use for rectangular geofences

# Satellite
QGeoSatelliteInfo,     # Satellite data - Use to get satellite info
QGeoSatelliteInfoSource, # Satellite source - Use to access GPS satellites
)
# ============================================
# QtSerialPort - Serial Communication
# ============================================
from PyQt5.QtSerialPort import (
QSerialPort,           # Serial port - Use to communicate with Arduino, serial devices
QSerialPortInfo,       # Port information - Use to list available serial ports
)
# ============================================
# QtTest - Unit Testing
# ============================================
from PyQt5.QtTest import (
QTest,                 # Test functions - Use for GUI testing (clicks, keys, etc.)
QSignalSpy,            # Signal spy - Use to monitor signal emissions in tests
)
# ============================================
# QtHelp - Help System
# ============================================
from PyQt5.QtHelp import (
QHelpEngine,           # Help engine - Use to create help browser
QHelpContentWidget,    # Help content tree - Use for help table of contents
QHelpIndexWidget,      # Help index - Use for help keyword index
QHelpSearchEngine,     # Help search - Use for full-text help search
QHelpSearchQueryWidget,# Search query UI - Use for search input
QHelpSearchResultWidget, # Search results - Use to display search results
)
# ============================================
# QtDesigner - Qt Designer Integration
# ============================================
from PyQt5.QtDesigner import (
QDesignerFormWindowInterface,    # Form window - Use in Designer plugins
QDesignerFormWindowManagerInterface, # Form manager - Use to manage forms
QDesignerFormEditorInterface,    # Form editor - Use for Designer core
QDesignerWidgetBoxInterface,     # Widget box - Use for widget palette
)
# ============================================
# Platform-Specific Extensions
# ============================================
# QtWinExtras - Windows-specific features
try:
from PyQt5.QtWinExtras import (
QWinTaskbarButton,     # Taskbar button - Use for Windows taskbar integration
QWinTaskbarProgress,   # Progress on taskbar - Use to show progress in taskbar
QWinJumpList,          # Jump list - Use for Windows jump lists
QWinJumpListCategory,  # Jump list category - Use to organize jump list
QWinJumpListItem,      # Jump list item - Use for jump list entries
QWinThumbnailToolBar,  # Thumbnail toolbar - Use for preview toolbar
QWinThumbnailToolButton, # Thumbnail button - Use for preview buttons
)
except ImportError:
pass  # Not on Windows - these modules are Windows-only
QtMacExtras - macOS-specific features
try:
from PyQt5.QtMacExtras import (
QMacToolBar,           # Mac toolbar - Use for native macOS toolbar
QMacToolBarItem,       # Toolbar item - Use for toolbar buttons
)
except ImportError:
pass  # Not on macOS - these modules are macOS-only
QtX11Extras - X11/Linux-specific
try:
from PyQt5.QtX11Extras import (
QX11Info,              # X11 info - Use to get X11 display information
)
except ImportError:
pass  # Not on X11/Linux - this module is X11-only
# ============================================
# UI File Loader
# ============================================
from PyQt5 import uic          # UI file loader - Use to load .ui files from Qt Designer
# ============================================
# Python Standard Library
# ============================================
import sys                     # System functions - Use for sys.argv (arguments) and sys.exit() (exit app)



## **Quick Reference by Use Case:**

# **Building a basic GUI app:** QApplication, QMainWindow, QWidget, QPushButton, QLabel, QVBoxLayout

# **Forms and input:** QLineEdit, QSpinBox, QComboBox, QCheckBox, QRadioButton, QFormLayout

# **Displaying data:** QTableWidget, QListWidget, QTreeWidget, QLabel, QTextBrowser

# **File operations:** QFileDialog, QFile, QDir, QFileInfo

# **Network/Web:** QNetworkAccessManager, QWebEngineView

# **Timers and threading:** QTimer, QThread, QThreadPool

# **Database:** QSqlDatabase, QSqlTableModel, QSqlQuery

# **Graphics:** QGraphicsView, QGraphicsScene, QPainter, QPixmap

# **Media:** QMediaPlayer, QVideoWidget, QCamera

# This is the **COMPLETE PyQt5 reference with purposes!** 🎉Claude is AI and can make mistakes. Please double-check responses.