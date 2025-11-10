"""
Test cases for FFmpeg GUI application
"""

import pytest
from PyQt5.QtWidgets import QApplication
from ffmpeg_gui.main import MainWindow
from ffmpeg_gui.processor import FFmpegProcessor

@pytest.fixture
def app(qtbot):
    test_app = QApplication([])
    return test_app

@pytest.fixture
def main_window(app, qtbot):
    window = MainWindow()
    qtbot.addWidget(window)
    return window

def test_ffmpeg_installation():
    """Test if FFmpeg is properly installed"""
    assert FFmpegProcessor.check_ffmpeg() == True, "FFmpeg is not installed or accessible"

def test_window_title(main_window):
    """Test if the window title is set correctly"""
    assert main_window.windowTitle() == "FFmpeg GUI"

def test_initial_button_state(main_window):
    """Test if the process button is initially disabled"""
    assert main_window.process_btn.isEnabled() == False

def test_progress_bar_initial_value(main_window):
    """Test if the progress bar starts at 0"""
    assert main_window.progress_bar.value() == 0
