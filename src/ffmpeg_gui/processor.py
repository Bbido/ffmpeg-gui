"""
FFmpeg video processing module for FFmpeg GUI
"""

import os
import subprocess
import ffmpeg
from tqdm import tqdm

class FFmpegProcessor:
    @staticmethod
    def check_ffmpeg():
        """Check if FFmpeg is installed and accessible"""
        try:
            subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
            return True
        except (subprocess.SubprocessError, FileNotFoundError):
            return False

    @staticmethod
    def get_video_info(input_file):
        """Get video metadata using ffmpeg-python"""
        try:
            probe = ffmpeg.probe(input_file)
            video_info = next(s for s in probe['streams'] if s['codec_type'] == 'video')
            return {
                'duration': float(probe['format']['duration']),
                'width': int(video_info['width']),
                'height': int(video_info['height']),
                'format': probe['format']['format_name']
            }
        except ffmpeg.Error as e:
            raise Exception(f"Error reading video info: {e.stderr.decode()}")

    @staticmethod
    def trim_video(input_file, output_file, start_time, duration, callback=None):
        """Trim video using FFmpeg"""
        try:
            stream = ffmpeg.input(input_file, ss=start_time, t=duration)
            stream = ffmpeg.output(stream, output_file, acodec='copy', vcodec='copy')
            ffmpeg.run(stream, overwrite_output=True, capture_stdout=True, capture_stderr=True)
            
            if callback:
                callback(100)  # Signal completion
            return True
        except ffmpeg.Error as e:
            raise Exception(f"Error trimming video: {e.stderr.decode()}")

    @staticmethod
    def convert_format(input_file, output_file, format_options=None, callback=None):
        """Convert video format using FFmpeg"""
        try:
            stream = ffmpeg.input(input_file)
            if format_options:
                stream = ffmpeg.output(stream, output_file, **format_options)
            else:
                stream = ffmpeg.output(stream, output_file)
            ffmpeg.run(stream, overwrite_output=True, capture_stdout=True, capture_stderr=True)
            
            if callback:
                callback(100)  # Signal completion
            return True
        except ffmpeg.Error as e:
            raise Exception(f"Error converting video: {e.stderr.decode()}")

    @staticmethod
    def add_subtitles(input_file, subtitle_file, output_file, callback=None):
        """Add subtitles to video using FFmpeg"""
        try:
            stream = ffmpeg.input(input_file)
            stream = ffmpeg.output(stream, output_file, vf=f"subtitles='{subtitle_file}'")
            ffmpeg.run(stream, overwrite_output=True, capture_stdout=True, capture_stderr=True)
            
            if callback:
                callback(100)  # Signal completion
            return True
        except ffmpeg.Error as e:
            raise Exception(f"Error adding subtitles: {e.stderr.decode()}")

    @staticmethod
    def batch_process(input_files, output_dir, process_func, callback=None):
        """Process multiple files using the specified function"""
        results = []
        for i, input_file in enumerate(input_files):
            try:
                filename = os.path.basename(input_file)
                output_file = os.path.join(output_dir, f"processed_{filename}")
                process_func(input_file, output_file)
                results.append((input_file, True, None))
                
                if callback:
                    progress = ((i + 1) / len(input_files)) * 100
                    callback(progress)
            except Exception as e:
                results.append((input_file, False, str(e)))
                
        return results
