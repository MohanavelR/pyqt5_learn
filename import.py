# QtWidgets - UI Components
from PyQt5.QtWidgets import (
    QApplication,           # Main application
    QMainWindow,           # Main window with menubar/toolbar
    QWidget,               # Base widget class
    QDialog,               # Dialog window
    
    # Buttons
    QPushButton,           # Standard button
    QRadioButton,          # Radio button (exclusive choice)
    QCheckBox,             # Checkbox
    QToolButton,           # Toolbar button
    QCommandLinkButton,    # Vista-style command link
    
    # Input Widgets
    QLineEdit,             # Single line text input
    QTextEdit,             # Multi-line text editor
    QPlainTextEdit,        # Plain text editor (faster)
    QSpinBox,              # Integer spinner
    QDoubleSpinBox,        # Decimal spinner
    QComboBox,             # Dropdown list
    QFontComboBox,         # Font selector dropdown
    QSlider,               # Slider control
    QDial,                 # Circular dial
    QDateEdit,             # Date input
    QTimeEdit,             # Time input
    QDateTimeEdit,         # Date and time input
    
    # Display Widgets
    QLabel,                # Text/image display
    QLCDNumber,            # LCD number display
    QProgressBar,          # Progress bar
    QCalendarWidget,       # Calendar
    
    # Containers
    QGroupBox,             # Group box with title
    QScrollArea,           # Scrollable area
    QToolBox,              # Stacked widget with tabs
    QTabWidget,            # Tab container
    QStackedWidget,        # Stacked pages
    QSplitter,             # Adjustable splitter
    QMdiArea,              # Multiple document interface
    QDockWidget,           # Dockable widget
    
    # Layouts
    QVBoxLayout,           # Vertical layout
    QHBoxLayout,           # Horizontal layout
    QGridLayout,           # Grid layout
    QFormLayout,           # Form layout (label-field pairs)
    QStackedLayout,        # Stacked layout
    
    # Lists and Trees
    QListWidget,           # Simple list
    QListWidgetItem,       # List item
    QTreeWidget,           # Tree view
    QTreeWidgetItem,       # Tree item
    QTableWidget,          # Simple table
    QTableWidgetItem,      # Table item
    
    # Views (Model-View)
    QListView,             # List view
    QTreeView,             # Tree view
    QTableView,            # Table view
    QColumnView,           # Column view
    
    # Menus and Toolbars
    QMenuBar,              # Menu bar
    QMenu,                 # Menu
    QAction,               # Action for menus/toolbars
    QToolBar,              # Toolbar
    QStatusBar,            # Status bar
    
    # Dialogs
    QMessageBox,           # Message dialog
    QInputDialog,          # Input dialog
    QFileDialog,           # File open/save dialog
    QColorDialog,          # Color picker
    QFontDialog,           # Font picker
    QProgressDialog,       # Progress dialog
    QErrorMessage,         # Error message dialog
    
    # Other Widgets
    QFrame,                # Frame with borders
    QSizeGrip,             # Resize grip
    QRubberBand,           # Rubber band for selection
    QSpacerItem,           # Spacer for layouts
    QButtonGroup,          # Button group manager
)

# QtCore - Core functionality
from PyQt5.QtCore import (
    Qt,                    # Enums and constants
    QTimer,                # Timer
    QTime,                 # Time handling
    QDate,                 # Date handling
    QDateTime,             # Date and time
    QObject,               # Base object class
    QThread,               # Threading
    QUrl,                  # URL handling
    QSize,                 # Size (width, height)
    QPoint,                # Point (x, y)
    QRect,                 # Rectangle
    QByteArray,            # Byte array
    QFile,                 # File operations
    QIODevice,             # I/O device base
    QTextStream,           # Text stream
    QDataStream,           # Data stream
    QSettings,             # Application settings
    QVariant,              # Variant data type
    QModelIndex,           # Model index
    QAbstractTableModel,   # Abstract table model
    QAbstractListModel,    # Abstract list model
    QStringListModel,      # String list model
    pyqtSignal,            # Signal decorator
    pyqtSlot,              # Slot decorator
    QPropertyAnimation,    # Property animation
    QEasingCurve,          # Animation easing
    QMimeData,             # MIME data for drag-drop
    QEvent,                # Event base class
    QTimerEvent,           # Timer event
)

# QtGui - Graphics and visual elements
from PyQt5.QtGui import (
    QIcon,                 # Icons
    QPixmap,               # Images/pixmaps
    QImage,                # Image handling
    QPainter,              # Painting/drawing
    QPen,                  # Pen for drawing
    QBrush,                # Brush for filling
    QColor,                # Color
    QFont,                 # Font
    QFontMetrics,          # Font measurements
    QPalette,              # Color palette
    QCursor,               # Mouse cursor
    QKeySequence,          # Keyboard shortcuts
    QTextCursor,           # Text cursor
    QTextDocument,         # Text document
    QTextCharFormat,       # Text character format
    QSyntaxHighlighter,    # Syntax highlighting
    QPaintEvent,           # Paint event
    QMouseEvent,           # Mouse event
    QKeyEvent,             # Keyboard event
    QResizeEvent,          # Resize event
    QCloseEvent,           # Close event
    QDragEnterEvent,       # Drag enter event
    QDropEvent,            # Drop event
    QPolygon,              # Polygon
    QLinearGradient,       # Linear gradient
    QRadialGradient,       # Radial gradient
    QConicalGradient,      # Conical gradient
    QTransform,            # 2D transformations
    QValidator,            # Input validator
    QIntValidator,         # Integer validator
    QDoubleValidator,      # Double validator
    QRegExpValidator,      # Regex validator
)

# QtMultimedia - Audio/Video
from PyQt5.QtMultimedia import (
    QMediaPlayer,          # Media player
    QMediaContent,         # Media content
    QAudioOutput,          # Audio output
    QSound,                # Simple sound playback
)

# QtMultimediaWidgets - Multimedia widgets
from PyQt5.QtMultimediaWidgets import (
    QVideoWidget,          # Video display widget
)

# QtNetwork - Network operations
from PyQt5.QtNetwork import (
    QNetworkAccessManager, # Network access
    QNetworkRequest,       # Network request
    QNetworkReply,         # Network reply
)

# QtWebEngineWidgets - Web browser
from PyQt5.QtWebEngineWidgets import (
    QWebEngineView,        # Web view widget
    QWebEnginePage,        # Web page
)

# QtChart - Charts and graphs
from PyQt5.QtChart import (
    QChart,                # Chart
    QChartView,            # Chart view
    QLineSeries,           # Line series
    QBarSeries,            # Bar series
    QPieSeries,            # Pie series
)

# uic - UI file loader
from PyQt5 import uic

# ==========================================================================
# ============================================
# ADDITIONAL QtWidgets
# ============================================
from PyQt5.QtWidgets import (
    # Additional Input Widgets
    QKeySequenceEdit,      # Keyboard shortcut editor
    
    # Additional Display Widgets
    QTextBrowser,          # Read-only rich text browser
    
    # Additional Containers
    QWizard,               # Wizard dialog
    QWizardPage,           # Wizard page
    
    # Additional Dialogs
    QPrintDialog,          # Print dialog
    QPrintPreviewDialog,   # Print preview
    QPageSetupDialog,      # Page setup dialog
    
    # Model-View Related
    QAbstractItemView,     # Base for item views
    QHeaderView,           # Header for views
    QItemDelegate,         # Item delegate
    QStyledItemDelegate,   # Styled item delegate
    QDataWidgetMapper,     # Maps model to widgets
    
    # Graphics View Framework
    QGraphicsView,         # Graphics view
    QGraphicsScene,        # Graphics scene
    QGraphicsItem,         # Graphics item base
    QGraphicsRectItem,     # Rectangle item
    QGraphicsEllipseItem,  # Ellipse item
    QGraphicsLineItem,     # Line item
    QGraphicsTextItem,     # Text item
    QGraphicsPixmapItem,   # Pixmap item
    QGraphicsPolygonItem,  # Polygon item
    QGraphicsPathItem,     # Path item
    QGraphicsItemGroup,    # Item group
    QGraphicsProxyWidget,  # Proxy widget
    
    # Additional UI Elements
    QSizePolicy,           # Size policy for widgets
    QLayout,               # Base layout class
    QWidgetAction,         # Widget in menu/toolbar
    QActionGroup,          # Action group
    QUndoView,             # Undo/redo view
    QCompleter,            # Auto-completion
    QSystemTrayIcon,       # System tray icon
    
    # File System
    QFileSystemModel,      # File system model
    QDirModel,             # Directory model (deprecated)
    
    # Desktop Integration
    QDesktopWidget,        # Desktop information
    QStyle,                # Style interface
    QStyleFactory,         # Style creation
    QStyleOption,          # Style options
    QStylePainter,         # Style painting
    
    # Gestures
    QGesture,              # Base gesture
    QSwipeGesture,         # Swipe gesture
    QPinchGesture,         # Pinch gesture
    QPanGesture,           # Pan gesture
    QTapGesture,           # Tap gesture
    QTapAndHoldGesture,    # Tap and hold gesture
    
    # Scroller
    QScroller,             # Kinetic scrolling
    QScrollBar,            # Scroll bar
    
    # Shortcuts
    QShortcut,             # Keyboard shortcut
)

# ============================================
# ADDITIONAL QtCore
# ============================================
from PyQt5.QtCore import (
    # Additional Time/Date
    QElapsedTimer,         # Elapsed time measurement
    QDeadlineTimer,        # Deadline timer
    QTimeZone,             # Time zone
    QCalendar,             # Calendar system
    
    # Additional Geometry
    QPointF,               # Floating point coordinate
    QRectF,                # Floating point rectangle
    QSizeF,                # Floating point size
    QLine,                 # Integer line
    QLineF,                # Floating point line
    QMargins,              # Margins
    QMarginsF,             # Floating point margins
    
    # Files and Directories
    QDir,                  # Directory operations
    QFileInfo,             # File information
    QFileSystemWatcher,    # File system monitoring
    QTemporaryFile,        # Temporary file
    QTemporaryDir,         # Temporary directory
    QSaveFile,             # Safe file writing
    
    # Process and Threading
    QProcess,              # External process
    QThreadPool,           # Thread pool
    QRunnable,             # Runnable task
    QMutex,                # Mutex lock
    QSemaphore,            # Semaphore
    QWaitCondition,        # Wait condition
    QReadWriteLock,        # Read-write lock
    
    # Signals and Slots
    QSignalMapper,         # Signal mapping (deprecated)
    QSignalBlocker,        # Temporary signal blocking
    
    # Models
    QSortFilterProxyModel, # Sorting/filtering proxy
    QIdentityProxyModel,   # Identity proxy
    QStandardItemModel,    # Standard item model
    QStandardItem,         # Standard item
    
    # Animation
    QAbstractAnimation,    # Animation base
    QAnimationGroup,       # Animation group
    QParallelAnimationGroup,  # Parallel animations
    QSequentialAnimationGroup, # Sequential animations
    QPauseAnimation,       # Pause animation
    QVariantAnimation,     # Variant animation
    
    # State Machine
    QStateMachine,         # State machine
    QState,                # State
    QFinalState,           # Final state
    QHistoryState,         # History state
    QSignalTransition,     # Signal transition
    QEventTransition,      # Event transition
    
    # Additional Data Types
    QUuid,                 # Universally unique identifier
    QJsonDocument,         # JSON document
    QJsonObject,           # JSON object
    QJsonArray,            # JSON array
    QJsonValue,            # JSON value
    QXmlStreamReader,      # XML stream reader
    QXmlStreamWriter,      # XML stream writer
    QRegExp,               # Regular expression (old)
    QRegularExpression,    # Regular expression (new)
    QRegularExpressionMatch, # Regex match
    
    # Library and Plugins
    QLibrary,              # Shared library
    QPluginLoader,         # Plugin loader
    
    # System
    QSysInfo,              # System information
    QStorageInfo,          # Storage information
    QCommandLineParser,    # Command line parser
    QCommandLineOption,    # Command line option
    QResource,             # Resource system
    QLocale,               # Locale information
    QTranslator,           # Translation
    
    # Core Application
    QCoreApplication,      # Core application (non-GUI)
    QEventLoop,            # Event loop
    QAbstractEventDispatcher, # Event dispatcher
    
    # Meta-Object System
    QMetaObject,           # Meta-object
    QMetaMethod,           # Meta-method
    QMetaProperty,         # Meta-property
    QMetaEnum,             # Meta-enum
    QMetaClassInfo,        # Meta-class info
    
    # Additional Events
    QChildEvent,           # Child event
    QDynamicPropertyChangeEvent, # Property change event
    
    # Item Models
    QAbstractItemModel,    # Abstract item model
    QAbstractProxyModel,   # Abstract proxy model
    QPersistentModelIndex, # Persistent model index
    QItemSelection,        # Item selection
    QItemSelectionModel,   # Selection model
    QItemSelectionRange,   # Selection range
    
    # URL and Encoding
    QUrlQuery,             # URL query
    QTextCodec,            # Text codec
    QTextEncoder,          # Text encoder
    QTextDecoder,          # Text decoder
    
    # Misc
    QLockFile,             # Lock file
    QVersionNumber,        # Version number
    QOperatingSystemVersion, # OS version
    QRandomGenerator,      # Random number generator
    QCollator,             # String collation
    QCryptographicHash,    # Cryptographic hash
    QMessageAuthenticationCode, # MAC
)

# ============================================
# ADDITIONAL QtGui
# ============================================
from PyQt5.QtGui import (
    # Additional Drawing
    QPainterPath,          # Painter path
    QPicture,              # Recording/replaying QPainter
    QBitmap,               # Monochrome pixmap
    QRegion,               # Clip region
    QMatrix,               # 2D matrix (deprecated)
    QMatrix4x4,            # 4x4 matrix
    QVector2D,             # 2D vector
    QVector3D,             # 3D vector
    QVector4D,             # 4D vector
    QQuaternion,           # Quaternion
    
    # Text and Fonts
    QTextLayout,           # Text layout
    QTextLine,             # Text line
    QTextBlock,            # Text block
    QTextBlockFormat,      # Text block format
    QTextFormat,           # Base text format
    QTextFrameFormat,      # Text frame format
    QTextTableFormat,      # Text table format
    QTextListFormat,       # Text list format
    QTextImageFormat,      # Text image format
    QTextLength,           # Text length
    QTextOption,           # Text rendering options
    QTextFragment,         # Text fragment
    QTextFrame,            # Text frame
    QTextTable,            # Text table
    QTextList,             # Text list
    QFontDatabase,         # Font database
    QFontInfo,             # Font information
    QRawFont,              # Raw font access
    QGlyphRun,             # Glyph run
    QStaticText,           # Optimized text drawing
    
    # Additional Events
    QShowEvent,            # Show event
    QHideEvent,            # Hide event
    QMoveEvent,            # Move event
    QFocusEvent,           # Focus event
    QEnterEvent,           # Enter event
    QHoverEvent,           # Hover event
    QWheelEvent,           # Wheel event
    QTabletEvent,          # Tablet event
    QTouchEvent,           # Touch event
    QInputEvent,           # Input event base
    QContextMenuEvent,     # Context menu event
    QActionEvent,          # Action event
    QFileOpenEvent,        # File open event
    QHelpEvent,            # Help event
    QStatusTipEvent,       # Status tip event
    QWhatsThisClickedEvent,# What's This clicked
    QWindowStateChangeEvent, # Window state change
    QIconDragEvent,        # Icon drag event
    QInputMethodEvent,     # Input method event
    QInputMethodQueryEvent,# Input method query
    
    # Clipboard
    QClipboard,            # Clipboard access
    QDrag,                 # Drag operation
    
    # Window and Screen
    QWindow,               # Window
    QScreen,               # Screen information
    QSurface,              # Rendering surface
    QSurfaceFormat,        # Surface format
    QOpenGLContext,        # OpenGL context
    QOpenGLContextGroup,   # OpenGL context group
    
    # Session Management
    QSessionManager,       # Session manager
    
    # Input Method
    QInputMethod,          # Input method
    
    # Accessibility
    QAccessible,           # Accessibility
    QAccessibleInterface,  # Accessible interface
    
    # Additional Painting
    QPageSize,             # Page size
    QPageLayout,           # Page layout
    QPdfWriter,            # PDF writer
    QPaintDevice,          # Paint device base
    QPaintEngine,          # Paint engine
    QPaintEngineState,     # Paint engine state
    
    # Additional Graphics
    QPolygonF,             # Floating point polygon
    QGradient,             # Gradient base
    
    # Text Codecs (in QtGui for some versions)
    QTextCodec,            # Text codec (may be in QtCore)
    
    # Movie
    QMovie,                # Animated images
    
    # Icons and Cursors
    QIconEngine,           # Icon engine
    
    # Standard Item Model (sometimes in QtGui)
    QStandardItem,         # Standard item (may be in QtCore)
    QStandardItemModel,    # Standard model (may be in QtCore)
    
    # OpenGL (if available)
    QOpenGLWidget,         # OpenGL widget (usually in QtWidgets)
    QOpenGLBuffer,         # OpenGL buffer
    QOpenGLShader,         # OpenGL shader
    QOpenGLShaderProgram,  # OpenGL shader program
    QOpenGLTexture,        # OpenGL texture
    QOpenGLFramebufferObject, # OpenGL framebuffer
    QOpenGLVertexArrayObject, # OpenGL VAO
)

# ============================================
# ADDITIONAL QtMultimedia
# ============================================
from PyQt5.QtMultimedia import (
    QAudioFormat,          # Audio format
    QAudioDeviceInfo,      # Audio device info
    QAudioInput,           # Audio input
    QCamera,               # Camera
    QCameraInfo,           # Camera information
    QCameraImageCapture,   # Image capture
    QMediaPlaylist,        # Media playlist
    QMediaRecorder,        # Media recorder
    QAudioProbe,           # Audio probe
    QVideoProbe,           # Video probe
    QAudioRecorder,        # Audio recorder
    QVideoFrame,           # Video frame
    QAbstractVideoSurface, # Video surface
    QVideoSurfaceFormat,   # Video surface format
)

# ============================================
# ADDITIONAL QtNetwork
# ============================================
from PyQt5.QtNetwork import (
    QHostAddress,          # Host address
    QHostInfo,             # Host information
    QNetworkInterface,     # Network interface
    QNetworkAddressEntry,  # Network address entry
    QTcpSocket,            # TCP socket
    QUdpSocket,            # UDP socket
    QTcpServer,            # TCP server
    QLocalSocket,          # Local socket
    QLocalServer,          # Local server
    QSslSocket,            # SSL socket
    QSslConfiguration,     # SSL configuration
    QSslCertificate,       # SSL certificate
    QSslKey,               # SSL key
    QSslError,             # SSL error
    QNetworkProxy,         # Network proxy
    QNetworkProxyFactory,  # Proxy factory
    QNetworkProxyQuery,    # Proxy query
    QNetworkCookie,        # HTTP cookie
    QNetworkCookieJar,     # Cookie jar
    QNetworkConfiguration, # Network configuration
    QNetworkConfigurationManager, # Config manager
    QNetworkSession,       # Network session
    QHttpMultiPart,        # HTTP multipart
    QHttpPart,             # HTTP part
    QAuthenticator,        # HTTP authenticator
    QNetworkDiskCache,     # Disk cache
)

# ============================================
# ADDITIONAL QtWebEngineWidgets
# ============================================
from PyQt5.QtWebEngineWidgets import (
    QWebEngineSettings,    # Web engine settings
    QWebEngineProfile,     # Web engine profile
    QWebEngineScript,      # Web engine script
    QWebEngineHistory,     # Web browsing history
    QWebEngineHistoryItem, # History item
    QWebEngineCookieStore, # Cookie store
)

# ============================================
# QtChart - Complete
# ============================================
from PyQt5.QtChart import (
    QAreaSeries,           # Area series
    QScatterSeries,        # Scatter series
    QSplineSeries,         # Spline series
    QBarSet,               # Bar set
    QStackedBarSeries,     # Stacked bar series
    QPercentBarSeries,     # Percent bar series
    QHorizontalBarSeries,  # Horizontal bar series
    QHorizontalStackedBarSeries, # H. stacked bar
    QHorizontalPercentBarSeries, # H. percent bar
    QPieSlice,             # Pie slice
    QBoxPlotSeries,        # Box plot series
    QBoxSet,               # Box set
    QCandlestickSeries,    # Candlestick series
    QCandlestickSet,       # Candlestick set
    QValueAxis,            # Value axis
    QCategoryAxis,         # Category axis
    QBarCategoryAxis,      # Bar category axis
    QDateTimeAxis,         # DateTime axis
    QLogValueAxis,         # Logarithmic axis
    QLegend,               # Chart legend
    QLegendMarker,         # Legend marker
)

# ============================================
# QtSvg - SVG Support
# ============================================
from PyQt5.QtSvg import (
    QSvgWidget,            # SVG widget
    QSvgRenderer,          # SVG renderer
    QGraphicsSvgItem,      # Graphics SVG item
)

# ============================================
# QtPrintSupport - Printing
# ============================================
from PyQt5.QtPrintSupport import (
    QPrinter,              # Printer
    QPrintEngine,          # Print engine
    QPrintPreviewWidget,   # Print preview widget
    QPageSetupDialog,      # Page setup (also in QtWidgets)
    QPrintDialog,          # Print dialog (also in QtWidgets)
    QPrintPreviewDialog,   # Print preview (also in QtWidgets)
)

# ============================================
# QtSql - Database
# ============================================
from PyQt5.QtSql import (
    QSqlDatabase,          # SQL database connection
    QSqlQuery,             # SQL query
    QSqlTableModel,        # SQL table model
    QSqlQueryModel,        # SQL query model
    QSqlRelationalTableModel, # Relational table model
    QSqlRecord,            # SQL record
    QSqlField,             # SQL field
    QSqlIndex,             # SQL index
    QSqlError,             # SQL error
    QSqlDriver,            # SQL driver
    QSqlResult,            # SQL result
    QSqlRelation,          # SQL relation
    QSqlRelationalDelegate,# Relational delegate
)

# ============================================
# QtXml - XML (Deprecated, use QtCore instead)
# ============================================
from PyQt5.QtXml import (
    QDomDocument,          # DOM document
    QDomElement,           # DOM element
    QDomNode,              # DOM node
    QDomAttr,              # DOM attribute
    QDomText,              # DOM text
    QDomComment,           # DOM comment
    QDomCDATASection,      # DOM CDATA
    QDomProcessingInstruction, # DOM PI
    QDomEntityReference,   # DOM entity reference
    QDomDocumentFragment,  # DOM fragment
    QDomNodeList,          # DOM node list
    QDomNamedNodeMap,      # DOM named node map
)

# ============================================
# QtBluetooth - Bluetooth
# ============================================
from PyQt5.QtBluetooth import (
    QBluetoothDeviceDiscoveryAgent, # Device discovery
    QBluetoothDeviceInfo,  # Device information
    QBluetoothServiceDiscoveryAgent, # Service discovery
    QBluetoothServiceInfo, # Service information
    QBluetoothSocket,      # Bluetooth socket
    QBluetoothServer,      # Bluetooth server
    QBluetoothLocalDevice, # Local device
    QBluetoothAddress,     # Bluetooth address
    QBluetoothUuid,        # Bluetooth UUID
)

# ============================================
# QtPositioning - GPS/Location
# ============================================
from PyQt5.QtPositioning import (
    QGeoPositionInfo,      # Position info
    QGeoPositionInfoSource,# Position source
    QGeoCoordinate,        # Geographic coordinate
    QGeoAddress,           # Geographic address
    QGeoLocation,          # Geographic location
    QGeoAreaMonitorSource, # Area monitoring
    QGeoCircle,            # Circular area
    QGeoRectangle,         # Rectangular area
    QGeoSatelliteInfo,     # Satellite info
    QGeoSatelliteInfoSource, # Satellite source
)

# ============================================
# QtSerialPort - Serial Communication
# ============================================
from PyQt5.QtSerialPort import (
    QSerialPort,           # Serial port
    QSerialPortInfo,       # Serial port info
)

# ============================================
# QtTest - Unit Testing
# ============================================
from PyQt5.QtTest import (
    QTest,                 # Test functions
    QSignalSpy,            # Signal spy
)

# ============================================
# QtHelp - Help System
# ============================================
from PyQt5.QtHelp import (
    QHelpEngine,           # Help engine
    QHelpContentWidget,    # Help content widget
    QHelpIndexWidget,      # Help index widget
    QHelpSearchEngine,     # Help search engine
    QHelpSearchQueryWidget,# Search query widget
    QHelpSearchResultWidget, # Search results
)

# ============================================
# QtDesigner - Qt Designer Integration
# ============================================
from PyQt5.QtDesigner import (
    QDesignerFormWindowInterface,    # Form window
    QDesignerFormWindowManagerInterface, # Form manager
    QDesignerFormEditorInterface,    # Form editor
    QDesignerWidgetBoxInterface,     # Widget box
)

# ============================================
# Qt3DCore, Qt3DRender, Qt3DInput, etc.
# (3D Graphics - extensive modules)
# ============================================
# These are very large modules for 3D graphics
# Include if needed for 3D applications

# ============================================
# QtWinExtras - Windows-specific (Windows only)
# ============================================
try:
    from PyQt5.QtWinExtras import (
        QWinTaskbarButton,     # Taskbar button
        QWinTaskbarProgress,   # Taskbar progress
        QWinJumpList,          # Jump list
        QWinJumpListCategory,  # Jump list category
        QWinJumpListItem,      # Jump list item
        QWinThumbnailToolBar,  # Thumbnail toolbar
        QWinThumbnailToolButton, # Thumbnail button
    )
except ImportError:
    pass  # Not on Windows

# ============================================
# QtMacExtras - macOS-specific (macOS only)
# ============================================
try:
    from PyQt5.QtMacExtras import (
        QMacToolBar,           # Mac toolbar
        QMacToolBarItem,       # Mac toolbar item
    )
except ImportError:
    pass  # Not on macOS

# ============================================
# QtX11Extras - X11-specific (Linux only)
# ============================================
try:
    from PyQt5.QtX11Extras import (
        QX11Info,              # X11 information
    )
except ImportError:
    pass  # Not on X11/Linux
