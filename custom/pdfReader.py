# save_as: pdf_viewer.py
# Install requirements: pip install PyQt5 PyPDF2 pdfplumber

import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QPushButton, QTextEdit, QFileDialog, QMessageBox,
                             QLabel, QHBoxLayout, QProgressBar)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont

# Try importing PDF libraries
PDF_LIBRARY = None
try:
    import pdfplumber
    PDF_LIBRARY = 'pdfplumber'
    print("Using pdfplumber for PDF extraction")
except ImportError:
    pdfplumber = None
    try:
        import PyPDF2
        PDF_LIBRARY = 'PyPDF2'
        print("Using PyPDF2 for PDF extraction")
    except ImportError:
        PyPDF2 = None
        print("No PDF library found!")


class PDFExtractorThread(QThread):
    """Thread for extracting PDF text without freezing UI"""
    progress = pyqtSignal(int)
    finished = pyqtSignal(str, int)
    error = pyqtSignal(str)
    
    def __init__(self, file_path, library):
        super().__init__()
        self.file_path = file_path
        self.library = library
        
    def run(self):
        try:
            if self.library == 'pdfplumber':
                text, pages = self.extract_with_pdfplumber()
            else:
                text, pages = self.extract_with_pypdf2()
            self.finished.emit(text, pages)
        except Exception as e:
            self.error.emit(str(e))
    
    def extract_with_pdfplumber(self):
        """Extract text using pdfplumber"""
        text_content = ""
        with pdfplumber.open(self.file_path) as pdf:
            num_pages = len(pdf.pages)
            
            for page_num, page in enumerate(pdf.pages):
                # Update progress
                self.progress.emit(int((page_num + 1) / num_pages * 100))
                
                # Extract text
                page_text = page.extract_text()
                
                if page_text and page_text.strip():
                    text_content += f"\n{'='*70}\n"
                    text_content += f"Page {page_num + 1} of {num_pages}\n"
                    text_content += f"{'='*70}\n\n"
                    text_content += page_text.strip()
                    text_content += "\n\n"
                else:
                    text_content += f"\n{'='*70}\n"
                    text_content += f"Page {page_num + 1} of {num_pages}\n"
                    text_content += f"{'='*70}\n\n"
                    text_content += "[No extractable text on this page]\n\n"
        
        return text_content, num_pages
    
    def extract_with_pypdf2(self):
        """Extract text using PyPDF2"""
        text_content = ""
        with open(self.file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            num_pages = len(pdf_reader.pages)
            
            for page_num in range(num_pages):
                # Update progress
                self.progress.emit(int((page_num + 1) / num_pages * 100))
                
                # Extract text
                page = pdf_reader.pages[page_num]
                page_text = page.extract_text()
                
                if page_text and page_text.strip():
                    text_content += f"\n{'='*70}\n"
                    text_content += f"Page {page_num + 1} of {num_pages}\n"
                    text_content += f"{'='*70}\n\n"
                    text_content += page_text.strip()
                    text_content += "\n\n"
                else:
                    text_content += f"\n{'='*70}\n"
                    text_content += f"Page {page_num + 1} of {num_pages}\n"
                    text_content += f"{'='*70}\n\n"
                    text_content += "[No extractable text on this page]\n\n"
        
        return text_content, num_pages


class PDFViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.extractor_thread = None
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('PDF Text Viewer')
        self.setGeometry(100, 100, 1000, 750)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        layout = QVBoxLayout()
        central_widget.setLayout(layout)
        
        # Top section - Upload button and file info
        top_layout = QHBoxLayout()
        
        self.upload_btn = QPushButton('📁 Upload PDF')
        self.upload_btn.setFixedHeight(45)
        self.upload_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 15px;
                font-weight: bold;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:disabled {
                background-color: #BDBDBD;
            }
        """)
        self.upload_btn.clicked.connect(self.upload_pdf)
        
        self.file_label = QLabel('No file selected')
        self.file_label.setStyleSheet("color: #757575; font-size: 13px; font-weight: bold;")
        
        top_layout.addWidget(self.upload_btn)
        top_layout.addWidget(self.file_label, 1)
        
        layout.addLayout(top_layout)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #E0E0E0;
                border-radius: 5px;
                text-align: center;
                height: 25px;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        # Button row
        btn_layout = QHBoxLayout()
        
        self.clear_btn = QPushButton('🗑️ Clear')
        self.clear_btn.setFixedSize(100, 35)
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #F44336;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #D32F2F;
            }
            QPushButton:disabled {
                background-color: #BDBDBD;
            }
        """)
        self.clear_btn.clicked.connect(self.clear_text)
        self.clear_btn.setEnabled(False)
        
        self.copy_btn = QPushButton('📋 Copy All')
        self.copy_btn.setFixedSize(100, 35)
        self.copy_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #F57C00;
            }
            QPushButton:disabled {
                background-color: #BDBDBD;
            }
        """)
        self.copy_btn.clicked.connect(self.copy_all_text)
        self.copy_btn.setEnabled(False)
        
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addWidget(self.copy_btn)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        
        # Text display area
        self.text_display = QTextEdit()
        self.text_display.setReadOnly(False)  # Allow editing for copy
        self.text_display.setFont(QFont('Consolas', 10))
        self.text_display.setPlaceholderText('📄 PDF text will appear here after uploading...\n\nSupported formats: PDF')
        self.text_display.setStyleSheet("""
            QTextEdit {
                border: 2px solid #BDBDBD;
                border-radius: 8px;
                padding: 15px;
                background-color: #FFFFFF;
                line-height: 1.6;
            }
        """)
        
        layout.addWidget(self.text_display)
        
        # Status bar
        library_info = f'Ready | Using: {PDF_LIBRARY}' if PDF_LIBRARY else 'Ready | ⚠️ No PDF library installed'
        self.statusBar().showMessage(library_info)
        self.statusBar().setStyleSheet("QStatusBar { font-size: 11px; padding: 5px; }")
        
    def upload_pdf(self):
        """Open file dialog and load PDF"""
        if not PDF_LIBRARY:
            QMessageBox.warning(
                self,
                'Missing Library',
                '⚠️ No PDF library installed!\n\nPlease install:\n\n'
                '• pip install pdfplumber (recommended)\n'
                '• pip install PyPDF2 (alternative)'
            )
            return
            
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            'Select PDF File', 
            '', 
            'PDF Files (*.pdf);;All Files (*.*)'
        )
        
        if file_path and os.path.exists(file_path):
            self.load_pdf(file_path)
            
    def load_pdf(self, file_path):
        """Extract text from PDF using background thread"""
        # Disable UI during extraction
        self.upload_btn.setEnabled(False)
        self.clear_btn.setEnabled(False)
        self.copy_btn.setEnabled(False)
        self.text_display.clear()
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        self.statusBar().showMessage('⏳ Extracting text from PDF...')
        
        # Start extraction thread
        self.extractor_thread = PDFExtractorThread(file_path, PDF_LIBRARY)
        self.extractor_thread.progress.connect(self.update_progress)
        self.extractor_thread.finished.connect(lambda text, pages: self.on_extraction_complete(text, pages, file_path))
        self.extractor_thread.error.connect(self.on_extraction_error)
        self.extractor_thread.start()
    
    def update_progress(self, value):
        """Update progress bar"""
        self.progress_bar.setValue(value)
    
    def on_extraction_complete(self, text_content, num_pages, file_path):
        """Handle successful extraction"""
        # Display text
        self.text_display.setPlainText(text_content)
        
        # Update UI
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path) / 1024  # KB
        self.file_label.setText(f'✅ {file_name} | {num_pages} pages | {file_size:.1f} KB')
        self.file_label.setStyleSheet("color: #4CAF50; font-size: 13px; font-weight: bold;")
        
        self.clear_btn.setEnabled(True)
        self.copy_btn.setEnabled(True)
        self.upload_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        # Count extracted characters
        char_count = len(text_content)
        self.statusBar().showMessage(f'✅ Successfully extracted {char_count:,} characters from {num_pages} pages')
    
    def on_extraction_error(self, error_msg):
        """Handle extraction errors"""
        QMessageBox.critical(
            self, 
            'Extraction Error', 
            f'❌ Failed to extract text from PDF:\n\n{error_msg}'
        )
        
        self.upload_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        self.statusBar().showMessage('❌ Error during extraction')
    
    def copy_all_text(self):
        """Copy all text to clipboard"""
        clipboard = QApplication.clipboard()
        clipboard.setText(self.text_display.toPlainText())
        self.statusBar().showMessage('📋 Text copied to clipboard!', 3000)
            
    def clear_text(self):
        """Clear the text display"""
        self.text_display.clear()
        self.file_label.setText('No file selected')
        self.file_label.setStyleSheet("color: #757575; font-size: 13px; font-weight: bold;")
        self.clear_btn.setEnabled(False)
        self.copy_btn.setEnabled(False)
        library_info = f'Text cleared | Using: {PDF_LIBRARY}' if PDF_LIBRARY else 'Text cleared'
        self.statusBar().showMessage(library_info)


def main():
    # Check for PDF libraries
    if not PDF_LIBRARY:
        app = QApplication(sys.argv)
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Critical)
        msg.setWindowTitle('Missing Dependencies')
        msg.setText('❌ No PDF library found!')
        msg.setInformativeText(
            'Please install one of the following:\n\n'
            '1. pip install pdfplumber (Recommended)\n'
            '2. pip install PyPDF2 (Alternative)\n\n'
            'Then restart the application.'
        )
        msg.exec_()
        return
    
    app = QApplication(sys.argv)
    viewer = PDFViewer()
    viewer.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
