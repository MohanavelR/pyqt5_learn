"""
Threading in PyQt5 - Background Tasks
======================================
NEVER block the UI thread with long operations!

Qt provides threading to keep the UI responsive during:
- File I/O operations
- Network requests
- Heavy computations
- Database queries
"""

import time
from PyQt5.QtCore import QThread, pyqtSignal, QObject, QRunnable, QThreadPool


class WorkerThread(QThread):
    """
    QThread - Thread for Background Tasks
    =====================================
    
    QThread is Qt's threading class. It runs in a separate thread,
    preventing UI freezes.
    
    Key Concepts:
    - run(): The main thread function (override this)
    - start(): Starts the thread
    - quit(): Stops the thread gracefully
    - wait(): Waits for thread to finish
    - isRunning(): Check if thread is running
    
    Communication:
    - Use signals to communicate with main thread
    - NEVER directly modify UI from worker thread
    - Emit signals, which are thread-safe
    """
    
    # Custom signals for thread communication
    # =======================================
    # Signals are thread-safe and automatically queued to main thread
    
    progress = pyqtSignal(int)      # Progress update (0-100)
    status = pyqtSignal(str)        # Status message
    result = pyqtSignal(object)     # Result data
    error = pyqtSignal(str)         # Error message
    finished = pyqtSignal()         # Task completed
    
    def __init__(self, task_type="default"):
        super().__init__()
        self.task_type = task_type
        self._is_running = True
    
    def run(self):
        """
        Main thread function
        This runs in a SEPARATE thread, not the UI thread
        
        IMPORTANT:
        - Do NOT access UI widgets directly here
        - Use signals to communicate with main thread
        - Handle exceptions to prevent crashes
        """
        
        try:
            self.status.emit("Task started...")
            
            # Simulate long-running task
            for i in range(101):
                if not self._is_running:
                    break  # Allow thread to be stopped
                
                # Simulate work
                time.sleep(0.05)  # 50ms
                
                # Emit progress
                self.progress.emit(i)
                
                if i % 20 == 0:
                    self.status.emit(f"Processing... {i}%")
            
            # Emit result
            result_data = {"success": True, "value": 42}
            self.result.emit(result_data)
            
            self.status.emit("Task completed!")
            
        except Exception as e:
            # Emit error signal
            self.error.emit(f"Error: {str(e)}")
        
        finally:
            # Always emit finished signal
            self.finished.emit()
    
    def stop(self):
        """Stop the thread gracefully"""
        self._is_running = False


class WorkerSignals(QObject):
    """
    Signals for QRunnable
    QRunnable doesn't inherit from QObject, so we need a separate signals class
    """
    progress = pyqtSignal(int)
    status = pyqtSignal(str)
    result = pyqtSignal(object)
    error = pyqtSignal(str)
    finished = pyqtSignal()


class Worker(QRunnable):
    """
    QRunnable - Lightweight Thread Pool Task
    =========================================
    
    QRunnable is lighter than QThread and uses a thread pool.
    Use for short tasks that don't need fine-grained control.
    
    Advantages over QThread:
    - Automatic thread management (pool)
    - Less overhead
    - Better for many small tasks
    
    Disadvantages:
    - Can't stop easily (no stop() method)
    - Less control over thread lifecycle
    
    Usage:
    worker = Worker(my_function, arg1, arg2)
    QThreadPool.globalInstance().start(worker)
    """
    
    def __init__(self, fn, *args, **kwargs):
        super().__init__()
        self.fn = fn
        self.args = args
        self.kwargs = kwargs
        self.signals = WorkerSignals()
        
        # Auto-delete when finished
        self.setAutoDelete(True)
    
    def run(self):
        """Execute the function"""
        try:
            result = self.fn(*self.args, **self.kwargs)
            self.signals.result.emit(result)
        except Exception as e:
            self.signals.error.emit(str(e))
        finally:
            self.signals.finished.emit()


# Example usage in main window:
"""
class MainWindow(QMainWindow):
    def start_thread_task(self):
        '''Using QThread'''
        self.thread = WorkerThread()
        self.thread.progress.connect(self.update_progress)
        self.thread.status.connect(self.update_status)
        self.thread.result.connect(self.handle_result)
        self.thread.error.connect(self.handle_error)
        self.thread.finished.connect(self.task_finished)
        self.thread.start()
    
    def start_runnable_task(self):
        '''Using QRunnable'''
        worker = Worker(self.long_running_function, arg1, arg2)
        worker.signals.progress.connect(self.update_progress)
        worker.signals.finished.connect(self.task_finished)
        
        # Start in global thread pool
        QThreadPool.globalInstance().start(worker)
    
    def long_running_function(self, arg1, arg2):
        '''Function to run in background'''
        # Do heavy computation
        time.sleep(5)
        return "Result"
    
    def update_progress(self, value):
        self.progress_bar.setValue(value)
    
    def update_status(self, text):
        self.status_label.setText(text)
    
    def handle_result(self, data):
        print(f"Result: {data}")
    
    def handle_error(self, error):
        QMessageBox.critical(self, "Error", error)
    
    def task_finished(self):
        print("Task completed!")
"""


"""
THREADING PATTERNS
==================

1. SIMPLE BACKGROUND TASK
-------------------------
thread = WorkerThread()
thread.start()


2. WITH PROGRESS UPDATES
------------------------
thread = WorkerThread()
thread.progress.connect(progress_bar.setValue)
thread.start()


3. WITH RESULT HANDLING
-----------------------
thread = WorkerThread()
thread.result.connect(self.process_result)
thread.start()

def process_result(self, data):
    # Handle result in main thread
    self.label.setText(str(data))


4. MULTIPLE TASKS WITH THREAD POOL
----------------------------------
pool = QThreadPool.globalInstance()
pool.setMaxThreadCount(4)  # Max concurrent threads

for item in items:
    worker = Worker(process_item, item)
    pool.start(worker)


5. CANCELLABLE TASK
-------------------
class CancellableWorker(QThread):
    def __init__(self):
        super().__init__()
        self.cancelled = False
    
    def run(self):
        for i in range(100):
            if self.cancelled:
                break
            # Do work
    
    def cancel(self):
        self.cancelled = True

# In main window:
self.worker = CancellableWorker()
self.worker.start()

# To cancel:
self.worker.cancel()
self.worker.wait()  # Wait for thread to finish


THREADING RULES
===============

❌ NEVER DO THIS:
-----------------
class BadWorker(QThread):
    def run(self):
        # DON'T modify UI directly from thread!
        self.parent().label.setText("Bad!")  # ❌ CRASH!
        
        # DON'T create UI widgets in thread!
        button = QPushButton("Bad!")  # ❌ CRASH!


✅ ALWAYS DO THIS:
------------------
class GoodWorker(QThread):
    update_text = pyqtSignal(str)
    
    def run(self):
        # DO use signals
        self.update_text.emit("Good!")  # ✅ Safe!

# Connect in main thread:
worker.update_text.connect(label.setText)


COMMON MISTAKES
===============

1. ❌ Forgetting to store thread reference
   thread = WorkerThread()
   thread.start()  # Thread may be garbage collected!
   
   ✅ self.thread = WorkerThread()
   
2. ❌ Accessing UI from worker thread
   ✅ Use signals instead
   
3. ❌ Not handling exceptions in run()
   ✅ Use try/except and emit error signal
   
4. ❌ Starting same thread twice
   ✅ Create new thread instance
   
5. ❌ Not cleaning up finished threads
   ✅ Connect finished signal to deleteLater()


THREAD SAFETY TIPS
==================

✅ Only main thread can modify UI
✅ Use signals for thread communication
✅ Use QMutex for shared data (rare in PyQt)
✅ Store thread reference (self.thread = ...)
✅ Connect finished to cleanup
✅ Handle exceptions in run()
✅ Use QThreadPool for many tasks

Performance Notes:
- QThread: ~1ms overhead
- QRunnable: ~0.1ms overhead
- Python GIL: Multiple CPU-bound threads won't speed up pure Python code
- Use threading for I/O-bound tasks
- Use multiprocessing for CPU-bound tasks
"""