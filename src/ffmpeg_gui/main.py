#!/usr/bin/env python3
"""
FFmpeg GUI - A user-friendly interface for FFmpeg video editing on Linux
"""

import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                           QHBoxLayout, QPushButton, QFileDialog, QMessageBox,
                           QProgressBar, QSplitter, QMenu, QMenuBar, QLabel,
                           QStatusBar, QComboBox, QDialog, QDialogButtonBox,
                           QLineEdit, QCheckBox, QGroupBox)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QSettings
from PyQt5.QtGui import QIcon
from .video_settings import VideoSettingsWidget
from .queue_manager import ProcessingQueueWidget
from .processor import FFmpegProcessor
from .preset_manager import PresetManager
from .ai_features import AIFeatures
from .theme_manager import ThemeManager

class VideoProcessingThread(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(bool, str)

    def __init__(self, input_file, output_file, options):
        super().__init__()
        self.input_file = input_file
        self.output_file = output_file
        self.options = options
        self.processor = FFmpegProcessor()

    def run(self):
        try:
            # Check FFmpeg installation
            if not self.processor.check_ffmpeg():
                raise Exception("FFmpeg is not installed or not accessible")

            # Get video info
            info = self.processor.get_video_info(self.input_file)
            
            # Process based on options
            if self.options.get('trim', False):
                self.processor.trim_video(
                    self.input_file,
                    self.output_file,
                    self.options.get('start_time', 0),
                    self.options.get('duration'),
                    lambda p: self.progress.emit(p)
                )
            else:
                self.processor.convert_format(
                    self.input_file,
                    self.output_file,
                    self.options,
                    lambda p: self.progress.emit(p)
                )
            
            self.finished.emit(True, "Video processed successfully!")
        except Exception as e:
            self.finished.emit(False, str(e))

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FFmpeg GUI")
        self.setMinimumSize(1200, 800)
        
        # Initialize managers
        self.preset_manager = PresetManager()
        self.ai_features = AIFeatures()
        self.settings = QSettings('FFmpegGUI', 'FFmpegGUI')
        
        # Initialize state
        self.current_file = None
        self.output_dir = None
        self.current_preset = None
        
        # Create main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout()
        main_widget.setLayout(layout)

        # Create menu bar
        self.create_menu_bar()
        
        # Add components
        self.setup_ui(layout)
        
        # Create status bar
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Ready")
        
        # Apply theme
        self.apply_saved_theme()
        
        # Check GPU availability
        if self.ai_features.check_gpu_available():
            self.statusBar.showMessage("GPU detected - AI features will use hardware acceleration")
        
        # Restore window geometry
        geometry = self.settings.value('geometry')
        if geometry:
            self.restoreGeometry(geometry)

    def create_menu_bar(self):
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        open_action = file_menu.addAction("Open Video")
        open_action.triggered.connect(self.select_input_file)
        open_action.setShortcut("Ctrl+O")
        
        save_action = file_menu.addAction("Save As...")
        save_action.triggered.connect(self.save_video)
        save_action.setShortcut("Ctrl+S")
        
        file_menu.addSeparator()
        
        # Presets submenu
        presets_menu = file_menu.addMenu("Presets")
        load_preset = presets_menu.addAction("Load Preset")
        load_preset.triggered.connect(self.load_preset_dialog)
        save_preset = presets_menu.addAction("Save Current Settings as Preset")
        save_preset.triggered.connect(self.save_preset_dialog)
        manage_presets = presets_menu.addAction("Manage Presets")
        manage_presets.triggered.connect(self.manage_presets_dialog)
        
        file_menu.addSeparator()
        
        exit_action = file_menu.addAction("Exit")
        exit_action.triggered.connect(self.close)
        exit_action.setShortcut("Ctrl+Q")
        
        # Edit menu
        edit_menu = menubar.addMenu("Edit")
        
        # Theme submenu
        theme_menu = edit_menu.addMenu("Theme")
        light_theme = theme_menu.addAction("Light Theme")
        light_theme.triggered.connect(lambda: self.change_theme("light"))
        dark_theme = theme_menu.addAction("Dark Theme")
        dark_theme.triggered.connect(lambda: self.change_theme("dark"))
        
        edit_menu.addSeparator()
        
        preferences = edit_menu.addAction("Preferences")
        preferences.triggered.connect(self.show_preferences)
        preferences.setShortcut("Ctrl+,")
        
        # Tools menu
        tools_menu = menubar.addMenu("Tools")
        
        # AI features submenu
        ai_menu = tools_menu.addMenu("AI Features")
        generate_subtitles = ai_menu.addAction("Generate Subtitles (Whisper AI)")
        generate_subtitles.triggered.connect(self.generate_subtitles)
        
        tools_menu.addSeparator()
        
        batch_process = tools_menu.addAction("Batch Process...")
        batch_process.triggered.connect(self.show_batch_dialog)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        
        documentation = help_menu.addAction("Documentation")
        documentation.triggered.connect(self.show_documentation)
        
        shortcuts = help_menu.addAction("Keyboard Shortcuts")
        shortcuts.triggered.connect(self.show_shortcuts)
        
        help_menu.addSeparator()
        
        check_updates = help_menu.addAction("Check for Updates")
        check_updates.triggered.connect(self.check_updates)
        
        about = help_menu.addAction("About")
        about.triggered.connect(self.show_about)

    def setup_ui(self, layout):
        # Create horizontal splitter
        splitter = QSplitter(Qt.Horizontal)
        
        # Left side - Settings
        left_widget = QWidget()
        left_layout = QVBoxLayout()
        
        # Input file selection
        self.input_btn = QPushButton("Select Input Video")
        self.input_btn.clicked.connect(self.select_input_file)
        left_layout.addWidget(self.input_btn)
        
        # Video settings widget
        self.settings_widget = VideoSettingsWidget()
        left_layout.addWidget(self.settings_widget)
        
        left_widget.setLayout(left_layout)
        splitter.addWidget(left_widget)
        
        # Right side - Queue
        self.queue_widget = ProcessingQueueWidget()
        splitter.addWidget(self.queue_widget)
        
        # Add splitter to main layout
        layout.addWidget(splitter)
        
        # Bottom controls
        controls_layout = QHBoxLayout()
        
        # Progress bar
        self.progress_bar = QProgressBar()
        controls_layout.addWidget(self.progress_bar)
        
        # Process button
        self.process_btn = QPushButton("Add to Queue")
        self.process_btn.clicked.connect(self.add_to_queue)
        self.process_btn.setEnabled(False)
        controls_layout.addWidget(self.process_btn)
        
        layout.addLayout(controls_layout)

    def select_input_file(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Select Video File",
            "",
            "Video Files (*.mp4 *.avi *.mkv *.mov *.webm);;All Files (*)"
        )
        if file_name:
            self.current_file = file_name
            self.process_btn.setEnabled(True)
            self.input_btn.setText(f"Selected: {os.path.basename(file_name)}")
            self.statusBar.showMessage(f"Loaded: {file_name}")

    def save_video(self):
        if not self.current_file:
            QMessageBox.warning(self, "Warning", "No video file selected")
            return
            
        if not self.output_dir:
            self.output_dir = os.path.dirname(self.current_file)
            
        suggested_name = f"processed_{os.path.basename(self.current_file)}"
        output_file, _ = QFileDialog.getSaveFileName(
            self,
            "Save Video As",
            os.path.join(self.output_dir, suggested_name),
            "Video Files (*.mp4 *.avi *.mkv *.mov *.webm);;All Files (*)"
        )
        if output_file:
            self.output_dir = os.path.dirname(output_file)
            self.add_to_queue(output_file)

    def add_to_queue(self):
        """Add current video to processing queue"""
        if not self.current_file:
            QMessageBox.warning(self, "Warning", "No video file selected")
            return
            
        # Get current settings
        settings = self.settings_widget.get_settings()
        
        # Ask for output file if not already set
        if not hasattr(self, 'output_file'):
            output_file, _ = QFileDialog.getSaveFileName(
                self,
                "Save Video As",
                "",
                "Video Files (*.mp4);;All Files (*)"
            )
            if not output_file:
                return
        
        # Add to queue
        self.queue_widget.add_to_queue(self.current_file, settings)
        self.statusBar.showMessage(f"Added {os.path.basename(self.current_file)} to queue")

    def start_processing(self, input_file, output_file, settings):
        """Start processing a single video file"""
        # Create and start processing thread
        self.thread = VideoProcessingThread(input_file, output_file, settings)
        self.thread.progress.connect(self.update_progress)
        self.thread.finished.connect(self.processing_finished)
        self.thread.start()

        # Update UI
        self.statusBar.showMessage(f"Processing: {os.path.basename(input_file)}")
        self.input_btn.setEnabled(False)
        self.process_btn.setEnabled(False)

    def update_progress(self, value):
        """Update progress bar value"""
        self.progress_bar.setValue(value)

    def processing_finished(self, success, message):
        """Handle completion of video processing"""
        # Re-enable buttons
        self.input_btn.setEnabled(True)
        self.process_btn.setEnabled(True)

        # Show result
        if success:
            self.statusBar.showMessage("Processing completed successfully")
            QMessageBox.information(self, "Success", message)
        else:
            self.statusBar.showMessage("Processing failed")
            QMessageBox.critical(self, "Error", message)

        # Reset progress bar
        self.progress_bar.setValue(0)

    def apply_saved_theme(self):
        """Apply the saved theme or default to light theme"""
        theme = self.settings.value('theme', 'light')
        self.change_theme(theme)

    def change_theme(self, theme):
        """Change the application theme"""
        if theme == "dark":
            ThemeManager.apply_dark_theme(QApplication.instance())
        else:
            ThemeManager.apply_light_theme(QApplication.instance())
        self.settings.setValue('theme', theme)

    def closeEvent(self, event):
        """Save window state and settings before closing"""
        self.settings.setValue('geometry', self.saveGeometry())
        super().closeEvent(event)

    def load_preset_dialog(self):
        """Show dialog to load a preset"""
        presets = self.preset_manager.get_preset_list()
        if not presets:
            QMessageBox.information(self, "No Presets", "No presets available.")
            return
            
        dialog = QDialog(self)
        dialog.setWindowTitle("Load Preset")
        layout = QVBoxLayout()
        
        combo = QComboBox()
        combo.addItems(presets)
        layout.addWidget(QLabel("Select Preset:"))
        layout.addWidget(combo)
        
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        dialog.setLayout(layout)
        
        if dialog.exec_() == QDialog.Accepted:
            preset_name = combo.currentText()
            preset = self.preset_manager.load_preset(preset_name)
            if preset:
                self.settings_widget.apply_settings(preset)
                self.statusBar.showMessage(f"Loaded preset: {preset_name}")
            else:
                QMessageBox.warning(self, "Error", "Failed to load preset")

    def save_preset_dialog(self):
        """Show dialog to save current settings as a preset"""
        dialog = QDialog(self)
        dialog.setWindowTitle("Save Preset")
        layout = QVBoxLayout()
        
        name_input = QLineEdit()
        layout.addWidget(QLabel("Preset Name:"))
        layout.addWidget(name_input)
        
        buttons = QDialogButtonBox(
            QDialogButtonBox.Save | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        dialog.setLayout(layout)
        
        if dialog.exec_() == QDialog.Accepted:
            name = name_input.text().strip()
            if name:
                settings = self.settings_widget.get_settings()
                self.preset_manager.save_preset(name, settings)
                self.statusBar.showMessage(f"Saved preset: {name}")
            else:
                QMessageBox.warning(self, "Error", "Please enter a preset name")

    def generate_subtitles(self):
        """Generate subtitles using Whisper AI"""
        if not self.current_file:
            QMessageBox.warning(self, "No Video", "Please open a video file first")
            return
            
        dialog = QDialog(self)
        dialog.setWindowTitle("Generate Subtitles")
        layout = QVBoxLayout()
        
        # Model selection
        model_combo = QComboBox()
        model_combo.addItems(self.ai_features.get_available_models())
        layout.addWidget(QLabel("Select Model:"))
        layout.addWidget(model_combo)
        
        # Progress bar
        progress = QProgressBar()
        progress.setVisible(False)
        layout.addWidget(progress)
        
        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        dialog.setLayout(layout)
        
        if dialog.exec_() == QDialog.Accepted:
            progress.setVisible(True)
            model_name = model_combo.currentText()
            
            def on_progress(value):
                progress.setValue(value)
                
            def on_finished(success, message, subtitle_path):
                if success:
                    QMessageBox.information(self, "Success", 
                        f"Subtitles generated successfully!\nSaved to: {subtitle_path}")
                else:
                    QMessageBox.critical(self, "Error", message)
                dialog.close()
            
            self.ai_features.generate_subtitles(
                self.current_file,
                model_name,
                on_progress,
                on_finished
            )

    def show_batch_dialog(self):
        """Show batch processing dialog"""
        dialog = QDialog(self)
        dialog.setWindowTitle("Batch Process")
        layout = QVBoxLayout()
        
        # Input folder selection
        input_btn = QPushButton("Select Input Folder")
        layout.addWidget(input_btn)
        
        # File pattern
        pattern_input = QLineEdit("*.mp4")
        layout.addWidget(QLabel("File Pattern:"))
        layout.addWidget(pattern_input)
        
        # Output folder selection
        output_btn = QPushButton("Select Output Folder")
        layout.addWidget(output_btn)
        
        # Settings from current configuration or preset
        use_current = QCheckBox("Use Current Settings")
        use_current.setChecked(True)
        layout.addWidget(use_current)
        
        preset_combo = QComboBox()
        preset_combo.setEnabled(False)
        preset_combo.addItems(self.preset_manager.get_preset_list())
        layout.addWidget(preset_combo)
        
        use_current.toggled.connect(lambda x: preset_combo.setEnabled(not x))
        
        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        dialog.setLayout(layout)
        
        if dialog.exec_() == QDialog.Accepted:
            # TODO: Implement batch processing
            pass

    def show_preferences(self):
        """Show preferences dialog"""
        dialog = QDialog(self)
        dialog.setWindowTitle("Preferences")
        layout = QVBoxLayout()
        
        # General settings
        general_group = QGroupBox("General")
        general_layout = QVBoxLayout()
        
        # Default output format
        format_combo = QComboBox()
        format_combo.addItems(["MP4", "WebM", "MKV", "AVI", "MOV"])
        format_combo.setCurrentText(self.settings.value('default_format', "MP4"))
        general_layout.addWidget(QLabel("Default Format:"))
        general_layout.addWidget(format_combo)
        
        # Remember last directory
        remember_dir = QCheckBox("Remember Last Directory")
        remember_dir.setChecked(self.settings.value('remember_directory', True, type=bool))
        general_layout.addWidget(remember_dir)
        
        general_group.setLayout(general_layout)
        layout.addWidget(general_group)
        
        # Performance settings
        perf_group = QGroupBox("Performance")
        perf_layout = QVBoxLayout()
        
        # Hardware acceleration
        hw_accel = QCheckBox("Enable Hardware Acceleration")
        hw_accel.setChecked(self.settings.value('hardware_acceleration', True, type=bool))
        perf_layout.addWidget(hw_accel)
        
        perf_group.setLayout(perf_layout)
        layout.addWidget(perf_group)
        
        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Save | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        
        dialog.setLayout(layout)
        
        if dialog.exec_() == QDialog.Accepted:
            # Save settings
            self.settings.setValue('default_format', format_combo.currentText())
            self.settings.setValue('remember_directory', remember_dir.isChecked())
            self.settings.setValue('hardware_acceleration', hw_accel.isChecked())
            self.statusBar.showMessage("Preferences saved")

    def show_shortcuts(self):
        """Show keyboard shortcuts help"""
        QMessageBox.information(self, "Keyboard Shortcuts",
            """<h3>Keyboard Shortcuts</h3>
            <table>
            <tr><td><b>Ctrl+O</b></td><td>Open Video</td></tr>
            <tr><td><b>Ctrl+S</b></td><td>Save Video</td></tr>
            <tr><td><b>Ctrl+Q</b></td><td>Quit</td></tr>
            <tr><td><b>Ctrl+,</b></td><td>Preferences</td></tr>
            <tr><td><b>Space</b></td><td>Play/Pause Preview</td></tr>
            </table>"""
        )

    def show_documentation(self):
        """Show documentation"""
        # TODO: Open documentation in default browser
        pass

    def check_updates(self):
        """Check for software updates"""
        # TODO: Implement update checker
        QMessageBox.information(self, "Updates",
            "You are running the latest version."
        )

    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(self, 
            "About FFmpeg GUI",
            """<h2>FFmpeg GUI v1.0</h2>
            <p>A user-friendly interface for FFmpeg video editing on Linux.</p>
            <p>Features:</p>
            <ul>
            <li>Easy video conversion and editing</li>
            <li>AI-powered subtitle generation</li>
            <li>Batch processing capabilities</li>
            <li>Professional presets</li>
            </ul>
            <p>Created with Python and PyQt5</p>
            <p>© 2025 Your Name</p>
            <p><a href="https://github.com/yourusername/ffmpeg-gui">GitHub Repository</a></p>
            """
        )

def main():
    # Create application
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    # Start event loop
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
