"""
Presets manager for FFmpeg GUI
"""

import json
import os
from pathlib import Path

class PresetManager:
    def __init__(self):
        self.presets_dir = Path.home() / ".ffmpeg-gui" / "presets"
        self.presets_dir.mkdir(parents=True, exist_ok=True)
        self.default_presets = {
            "YouTube 1080p": {
                "format": "mp4",
                "codec": "h264",
                "resolution": "1920x1080",
                "bitrate": "5000k",
                "audio_codec": "aac",
                "audio_bitrate": "192k",
                "preset": "medium",
                "fast_start": True
            },
            "YouTube 4K": {
                "format": "mp4",
                "codec": "h264",
                "resolution": "3840x2160",
                "bitrate": "20000k",
                "audio_codec": "aac",
                "audio_bitrate": "320k",
                "preset": "medium",
                "fast_start": True
            },
            "Twitter": {
                "format": "mp4",
                "codec": "h264",
                "resolution": "1280x720",
                "bitrate": "2500k",
                "audio_codec": "aac",
                "audio_bitrate": "128k",
                "max_duration": "140",
                "fast_start": True
            },
            "Instagram": {
                "format": "mp4",
                "codec": "h264",
                "resolution": "1080x1080",
                "bitrate": "3500k",
                "audio_codec": "aac",
                "audio_bitrate": "128k",
                "max_duration": "60",
                "fast_start": True
            },
            "Web Optimized": {
                "format": "mp4",
                "codec": "h264",
                "resolution": "1280x720",
                "bitrate": "2000k",
                "audio_codec": "aac",
                "audio_bitrate": "128k",
                "preset": "faster",
                "fast_start": True
            },
            "High Quality Archive": {
                "format": "mkv",
                "codec": "h265",
                "crf": "18",
                "audio_codec": "flac",
                "preset": "slow"
            }
        }
        self._initialize_presets()

    def _initialize_presets(self):
        """Initialize default presets if they don't exist"""
        for name, settings in self.default_presets.items():
            preset_file = self.presets_dir / f"{name.lower().replace(' ', '_')}.json"
            if not preset_file.exists():
                self.save_preset(name, settings)

    def get_preset_list(self):
        """Get list of available presets"""
        presets = []
        for preset_file in self.presets_dir.glob("*.json"):
            presets.append(preset_file.stem.replace('_', ' ').title())
        return sorted(presets)

    def load_preset(self, name):
        """Load a preset by name"""
        preset_file = self.presets_dir / f"{name.lower().replace(' ', '_')}.json"
        try:
            with open(preset_file, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return None

    def save_preset(self, name, settings):
        """Save a preset"""
        preset_file = self.presets_dir / f"{name.lower().replace(' ', '_')}.json"
        with open(preset_file, 'w') as f:
            json.dump(settings, f, indent=4)

    def delete_preset(self, name):
        """Delete a preset"""
        preset_file = self.presets_dir / f"{name.lower().replace(' ', '_')}.json"
        try:
            preset_file.unlink()
            return True
        except FileNotFoundError:
            return False
