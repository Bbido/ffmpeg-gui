from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ffmpeg-gui",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A user-friendly GUI for FFmpeg video editing on Linux",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/bbido/ffmpeg-gui",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: X11 Applications :: Qt",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Video",
        "Topic :: Multimedia :: Video :: Conversion",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyQt5>=5.15.9",
        "ffmpeg-python>=0.2.0",
        "tqdm>=4.65.0",
        "openai-whisper>=20231117",
    ],
    entry_points={
        "console_scripts": [
            "ffmpeg-gui=ffmpeg_gui.main:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
