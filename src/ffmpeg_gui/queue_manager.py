"""
Queue manager for batch processing in FFmpeg GUI
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                           QListWidget, QLabel, QProgressBar, QMenu)
from PyQt5.QtCore import Qt, pyqtSignal

class ProcessingQueueWidget(QWidget):
    process_started = pyqtSignal(str)  # Emits file path when processing starts
    process_completed = pyqtSignal(str, bool)  # Emits file path and success status

    def __init__(self, parent=None):
        super().__init__(parent)
        self.queue = []
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Queue list
        self.list_widget = QListWidget()
        self.list_widget.setContextMenuPolicy(Qt.CustomContextMenu)
        self.list_widget.customContextMenuRequested.connect(self.show_context_menu)
        layout.addWidget(QLabel("Processing Queue:"))
        layout.addWidget(self.list_widget)

        # Controls
        controls_layout = QHBoxLayout()
        
        # Clear button
        clear_btn = QPushButton("Clear Queue")
        clear_btn.clicked.connect(self.clear_queue)
        controls_layout.addWidget(clear_btn)
        
        # Process all button
        process_btn = QPushButton("Process All")
        process_btn.clicked.connect(self.process_queue)
        controls_layout.addWidget(process_btn)
        
        layout.addLayout(controls_layout)

        # Overall progress
        self.progress_bar = QProgressBar()
        layout.addWidget(QLabel("Overall Progress:"))
        layout.addWidget(self.progress_bar)

        self.setLayout(layout)

    def add_to_queue(self, file_path, settings):
        """Add a file to the processing queue"""
        self.queue.append({
            'file': file_path,
            'settings': settings,
            'status': 'pending'
        })
        self.list_widget.addItem(file_path)
        self.update_progress()

    def remove_from_queue(self, index):
        """Remove an item from the queue"""
        if 0 <= index < len(self.queue):
            self.queue.pop(index)
            self.list_widget.takeItem(index)
            self.update_progress()

    def clear_queue(self):
        """Clear all items from the queue"""
        self.queue.clear()
        self.list_widget.clear()
        self.update_progress()

    def process_queue(self):
        """Start processing all items in the queue"""
        # TODO: Implement queue processing
        pass

    def show_context_menu(self, position):
        """Show context menu for queue items"""
        menu = QMenu()
        remove_action = menu.addAction("Remove")
        move_up = menu.addAction("Move Up")
        move_down = menu.addAction("Move Down")
        
        action = menu.exec_(self.list_widget.mapToGlobal(position))
        
        if action == remove_action:
            current_row = self.list_widget.currentRow()
            self.remove_from_queue(current_row)

    def update_progress(self):
        """Update the overall progress bar"""
        total = len(self.queue)
        completed = sum(1 for item in self.queue if item['status'] == 'completed')
        
        if total > 0:
            progress = (completed / total) * 100
        else:
            progress = 0
            
        self.progress_bar.setValue(int(progress))
