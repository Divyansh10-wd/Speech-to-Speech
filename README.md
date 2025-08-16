# Speech Recognition System

A Python-based speech recognition system using Vosk speech recognition toolkit.

## Features

- Real-time speech recognition
- Support for English language
- Multiple speech processing modes
- Debug and diagnostic tools
- Easy setup and configuration

## Requirements

- Python 3.6+
- Vosk library
- PyAudio for audio input

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/speech-recognition-system.git
   cd speech-recognition-system
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Download Vosk models (optional):
   - Full model: `vosk-model-en-us-0.22`
   - Small model: `vosk-model-small-en-us-0.15`

## Usage

### Basic Speech Recognition
```bash
python speech.py
```

### Enhanced Speech Recognition
```bash
python speech_enhanced.py
```

### Debug Mode
```bash
python debug_test.py
```

### System Diagnostics
```bash
python diagnostic.py
```

## Files Description

- `speech.py` - Basic speech recognition implementation
- `speech_enhanced.py` - Enhanced version with additional features
- `speech_system_fixed.py` - Fixed version of the speech system
- `debug_test.py` - Debug testing utilities
- `diagnostic.py` - System diagnostics and health checks
- `requirements.txt` - Python dependencies
- `setup_guide.md` - Detailed setup instructions

## Model Information

This system uses Vosk speech recognition models. You can download the models from:
- [Vosk Models](https://alphacephei.com/vosk/models)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).
