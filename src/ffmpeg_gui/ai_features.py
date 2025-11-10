"""
AI features for FFmpeg GUI including automatic subtitles
"""

import os
import whisper
from pathlib import Path
import torch
from PyQt5.QtCore import QThread, pyqtSignal

class WhisperThread(QThread):
    progress = pyqtSignal(int)
    finished = pyqtSignal(bool, str, str)  # success, message, subtitle_path

    def __init__(self, input_file, model_size="small"):
        super().__init__()
        self.input_file = input_file
        self.model_size = model_size
        self.output_dir = Path(input_file).parent
        self.model = None

    def run(self):
        try:
            self.progress.emit(10)
            
            # Load model
            self.model = whisper.load_model(self.model_size)
            self.progress.emit(30)
            
            # Transcribe
            result = self.model.transcribe(self.input_file)
            self.progress.emit(80)
            
            # Save subtitles
            subtitle_path = os.path.join(
                self.output_dir,
                f"{Path(self.input_file).stem}.srt"
            )
            
            # Convert to SRT format
            with open(subtitle_path, 'w', encoding='utf-8') as f:
                for i, seg in enumerate(result["segments"], 1):
                    # Write subtitle number
                    f.write(f"{i}\n")
                    
                    # Write timestamp
                    start = self._format_timestamp(seg["start"])
                    end = self._format_timestamp(seg["end"])
                    f.write(f"{start} --> {end}\n")
                    
                    # Write text
                    f.write(f"{seg['text'].strip()}\n\n")
            
            self.progress.emit(100)
            self.finished.emit(True, "Subtitles generated successfully!", subtitle_path)
            
        except Exception as e:
            self.finished.emit(False, f"Error generating subtitles: {str(e)}", "")

    def _format_timestamp(self, seconds):
        """Convert seconds to SRT timestamp format"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        seconds = seconds % 60
        milliseconds = int((seconds % 1) * 1000)
        seconds = int(seconds)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"

class AIFeatures:
    def __init__(self):
        self.whisper_thread = None
        self.model_sizes = {
            "Tiny (fastest)": "tiny",
            "Base": "base",
            "Small (recommended)": "small",
            "Medium (more accurate)": "medium",
            "Large (most accurate)": "large"
        }

    def get_available_models(self):
        """Get list of available Whisper models"""
        return list(self.model_sizes.keys())

    def generate_subtitles(self, input_file, model_name, progress_callback=None, finished_callback=None):
        """Generate subtitles for a video using Whisper"""
        model_size = self.model_sizes.get(model_name, "small")
        
        self.whisper_thread = WhisperThread(input_file, model_size)
        
        if progress_callback:
            self.whisper_thread.progress.connect(progress_callback)
        if finished_callback:
            self.whisper_thread.finished.connect(finished_callback)
            
        self.whisper_thread.start()

    def check_gpu_available(self):
        """Check if CUDA GPU is available for faster processing"""
        return torch.cuda.is_available()
