# FFmpeg GUI

A powerful and user-friendly graphical interface for FFmpeg video editing on Linux, featuring AI-powered capabilities and professional presets.

[![PyPI version](https://badge.fury.io/py/ffmpeg-gui.svg)](https://badge.fury.io/py/ffmpeg-gui)
[![CI/CD](https://github.com/bbido/ffmpeg-gui/workflows/CI/CD/badge.svg)](https://github.com/bbido/ffmpeg-gui/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

![FFmpeg GUI Screenshot](docs/images/screenshot.png)

## Quick Start

### Install from PyPI
```bash
pip install ffmpeg-gui
```

### Run from Source
```bash
git clone https://github.com/bbido/ffmpeg-gui.git
cd ffmpeg-gui
./quickstart.sh
```

## Features

### Core Video Editing
- Intuitive interface for common video editing tasks
- Trim videos with precision timing
- Convert between multiple formats (MP4, WebM, MKV, AVI, MOV)
- Professional encoding presets
- Hardware-accelerated processing

### AI Features
- Automatic subtitle generation using Whisper AI
- Multiple language support
- GPU acceleration for faster processing
- High accuracy transcription

### Professional Tools
- Batch processing with pattern matching
- Custom preset management
- Progress tracking for long operations
- Hardware acceleration support
- Theme customization (Light/Dark modes)

### Format Support
- Video: MP4, WebM, MKV, AVI, MOV
- Codecs: H.264, H.265/HEVC, VP9, AV1
- Audio: AAC, MP3, FLAC
- Subtitles: SRT, SSA/ASS

## Requirements

- Python 3.8 or higher
- FFmpeg installed on your system
- PyQt5 for the GUI
- Additional Python packages (see requirements.txt)

## Installation

1. Ensure FFmpeg is installed on your system:
   ```bash
   # For Ubuntu/Debian
   sudo apt update && sudo apt install ffmpeg
   
   # For Fedora
   sudo dnf install ffmpeg
   ```

2. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/ffmpeg-gui.git
   cd ffmpeg-gui
   ```

3. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Linux/Mac
   ```

4. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the application:
   ```bash
   python src/ffmpeg_gui/main.py
   ```

2. Use the GUI to:
   - Select input video files
   - Choose output format and location
   - Apply video processing operations
   - Monitor progress
   - Save the processed video

## Development

### Project Structure

```
ffmpeg_gui/
├── docs/
│   └── ...
├── src/
│   └── ffmpeg_gui/
│       ├── __init__.py
│       ├── main.py
│       └── processor.py
├── tests/
│   └── ...
├── requirements.txt
└── README.md
```

### Running Tests

```bash
pytest tests/
```

## Contributing

1. Fork the repository
2. Create a new branch for your feature
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- FFmpeg team for their amazing video processing tool
- PyQt team for the GUI framework
- Contributors and users of this project
