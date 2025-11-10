"""
Video settings and configuration interface for FFmpeg GUI
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                           QComboBox, QSpinBox, QDoubleSpinBox, QCheckBox,
                           QGroupBox, QSlider, QPushButton)
from PyQt5.QtCore import Qt

class VideoSettingsWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        
        # Format Settings
        format_group = QGroupBox("Output Format")
        format_layout = QVBoxLayout()
        
        # Format selector
        format_box = QComboBox()
        format_box.addItems(["MP4", "WebM", "MKV", "AVI", "MOV"])
        format_layout.addWidget(QLabel("Format:"))
        format_layout.addWidget(format_box)
        
        # Video codec
        codec_box = QComboBox()
        codec_box.addItems(["H.264", "H.265/HEVC", "VP9", "AV1"])
        format_layout.addWidget(QLabel("Video Codec:"))
        format_layout.addWidget(codec_box)
        
        format_group.setLayout(format_layout)
        layout.addWidget(format_group)

        # Quality Settings
        quality_group = QGroupBox("Quality Settings")
        quality_layout = QVBoxLayout()
        
        # Resolution
        resolution_box = QComboBox()
        resolution_box.addItems(["Original", "4K (3840x2160)", "1080p", "720p", "480p"])
        quality_layout.addWidget(QLabel("Resolution:"))
        quality_layout.addWidget(resolution_box)
        
        # Bitrate
        bitrate_layout = QHBoxLayout()
        bitrate_spin = QSpinBox()
        bitrate_spin.setRange(500, 50000)
        bitrate_spin.setValue(2000)
        bitrate_spin.setSuffix(" kbps")
        bitrate_layout.addWidget(QLabel("Bitrate:"))
        bitrate_layout.addWidget(bitrate_spin)
        quality_layout.addLayout(bitrate_layout)
        
        quality_group.setLayout(quality_layout)
        layout.addWidget(quality_group)

        # Trim Settings
        trim_group = QGroupBox("Trim Video")
        trim_layout = QVBoxLayout()
        
        # Start time
        start_time = QDoubleSpinBox()
        start_time.setRange(0, 999999)
        start_time.setSuffix(" seconds")
        trim_layout.addWidget(QLabel("Start Time:"))
        trim_layout.addWidget(start_time)
        
        # Duration
        duration = QDoubleSpinBox()
        duration.setRange(0, 999999)
        duration.setSuffix(" seconds")
        trim_layout.addWidget(QLabel("Duration:"))
        trim_layout.addWidget(duration)
        
        trim_group.setLayout(trim_layout)
        layout.addWidget(trim_group)

        # Advanced Settings
        advanced_group = QGroupBox("Advanced Settings")
        advanced_layout = QVBoxLayout()
        
        # Hardware acceleration
        hw_accel = QCheckBox("Enable Hardware Acceleration")
        advanced_layout.addWidget(hw_accel)
        
        # Keep metadata
        keep_metadata = QCheckBox("Preserve Metadata")
        advanced_layout.addWidget(keep_metadata)
        
        # Fast start
        fast_start = QCheckBox("Enable Fast Start (Web Optimized)")
        fast_start.setChecked(True)
        advanced_layout.addWidget(fast_start)
        
        advanced_group.setLayout(advanced_layout)
        layout.addWidget(advanced_group)

        # Add stretch to push everything to the top
        layout.addStretch()
        
        self.setLayout(layout)

    def get_settings(self):
        """Return current video settings as a dictionary"""
        # TODO: Implement settings collection
        return {
            'format': 'mp4',
            'codec': 'h264',
            'resolution': 'original',
            'bitrate': 2000,
            'start_time': 0,
            'duration': None,
            'hw_accel': False,
            'keep_metadata': True,
            'fast_start': True
        }
