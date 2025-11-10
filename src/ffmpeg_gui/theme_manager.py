"""
Theme manager for FFmpeg GUI
"""

from PyQt5.QtGui import QPalette, QColor
from PyQt5.QtCore import Qt

class ThemeManager:
    @staticmethod
    def apply_dark_theme(app):
        """Apply dark theme to the application"""
        dark_palette = QPalette()

        # Set color roles using dark theme colors
        dark_palette.setColor(QPalette.Window, QColor(53, 53, 53))
        dark_palette.setColor(QPalette.WindowText, Qt.white)
        dark_palette.setColor(QPalette.Base, QColor(35, 35, 35))
        dark_palette.setColor(QPalette.AlternateBase, QColor(53, 53, 53))
        dark_palette.setColor(QPalette.ToolTipBase, QColor(25, 25, 25))
        dark_palette.setColor(QPalette.ToolTipText, Qt.white)
        dark_palette.setColor(QPalette.Text, Qt.white)
        dark_palette.setColor(QPalette.Button, QColor(53, 53, 53))
        dark_palette.setColor(QPalette.ButtonText, Qt.white)
        dark_palette.setColor(QPalette.BrightText, Qt.red)
        dark_palette.setColor(QPalette.Link, QColor(42, 130, 218))
        dark_palette.setColor(QPalette.Highlight, QColor(42, 130, 218))
        dark_palette.setColor(QPalette.HighlightedText, Qt.black)

        # Set the modified dark palette
        app.setPalette(dark_palette)

        # Set stylesheet for more customization
        app.setStyleSheet("""
            QToolTip { 
                color: #ffffff; 
                background-color: #2a82da; 
                border: 1px solid white; 
            }
            
            QMenuBar {
                background-color: #353535;
                color: white;
            }
            
            QMenuBar::item:selected {
                background-color: #2a82da;
            }
            
            QMenu {
                background-color: #353535;
                color: white;
                border: 1px solid #2a82da;
            }
            
            QMenu::item:selected {
                background-color: #2a82da;
            }
            
            QPushButton {
                background-color: #2a82da;
                color: white;
                border: none;
                padding: 5px 15px;
                border-radius: 3px;
            }
            
            QPushButton:hover {
                background-color: #3292ea;
            }
            
            QPushButton:pressed {
                background-color: #1a72ca;
            }
            
            QPushButton:disabled {
                background-color: #666666;
            }
            
            QProgressBar {
                border: 2px solid #2a82da;
                border-radius: 5px;
                text-align: center;
            }
            
            QProgressBar::chunk {
                background-color: #2a82da;
            }
            
            QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
                background-color: #454545;
                color: white;
                border: 1px solid #2a82da;
                border-radius: 3px;
                padding: 2px 5px;
            }
            
            QComboBox::drop-down {
                border: none;
            }
            
            QComboBox::down-arrow {
                image: url(down_arrow.png);
                width: 12px;
                height: 12px;
            }
            
            QSlider::groove:horizontal {
                border: 1px solid #999999;
                height: 8px;
                background: #454545;
                margin: 2px 0;
                border-radius: 4px;
            }
            
            QSlider::handle:horizontal {
                background: #2a82da;
                border: 1px solid #2a82da;
                width: 18px;
                margin: -2px 0;
                border-radius: 9px;
            }
            
            QCheckBox {
                color: white;
            }
            
            QCheckBox::indicator {
                width: 15px;
                height: 15px;
            }
            
            QGroupBox {
                border: 2px solid #2a82da;
                border-radius: 5px;
                margin-top: 1em;
                color: white;
            }
            
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top center;
                padding: 0 3px;
                color: white;
            }
        """)

    @staticmethod
    def apply_light_theme(app):
        """Apply light theme to the application"""
        app.setPalette(app.style().standardPalette())
        
        # Set stylesheet for light theme
        app.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                padding: 5px 15px;
                border-radius: 3px;
            }
            
            QPushButton:hover {
                background-color: #1088e4;
            }
            
            QPushButton:pressed {
                background-color: #006cbd;
            }
            
            QPushButton:disabled {
                background-color: #cccccc;
            }
            
            QProgressBar {
                border: 2px solid #0078d4;
                border-radius: 5px;
                text-align: center;
            }
            
            QProgressBar::chunk {
                background-color: #0078d4;
            }
            
            QGroupBox {
                border: 2px solid #0078d4;
                border-radius: 5px;
                margin-top: 1em;
            }
        """)
