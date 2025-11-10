# Contributing to FFmpeg GUI

Thank you for your interest in contributing to FFmpeg GUI! We welcome contributions from the community.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/yourusername/ffmpeg-gui.git
   cd ffmpeg-gui
   ```

3. Set up the development environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Linux/Mac
   pip install -r requirements.txt
   ```

4. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Guidelines

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings for classes and functions
- Keep functions focused and concise

### Testing
- Write tests for new features
- Ensure all tests pass before submitting PR
- Run tests with:
  ```bash
  pytest tests/
  ```

### Commit Messages
- Use clear, descriptive commit messages
- Start with a verb in imperative mood
- Keep first line under 50 characters
- Add detailed description if needed

Example:
```
Add batch processing feature

- Implement file pattern matching
- Add progress tracking
- Include error handling
```

### Pull Requests
1. Update your fork:
   ```bash
   git remote add upstream https://github.com/original/ffmpeg-gui.git
   git fetch upstream
   git rebase upstream/main
   ```

2. Push your changes:
   ```bash
   git push origin feature/your-feature-name
   ```

3. Create a Pull Request:
   - Use a clear title and description
   - Reference any related issues
   - Include screenshots if UI changes
   - Ensure CI checks pass

## Feature Requests and Bug Reports

- Use GitHub Issues to report bugs or request features
- Include clear steps to reproduce bugs
- Provide system information and logs
- Check existing issues before creating new ones

## License

By contributing, you agree that your contributions will be licensed under the project's MIT License.
