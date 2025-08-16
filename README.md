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

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Models included:
   - Full model: `vosk-model-en-us-0.22/`
   - Small model: `vosk-model-small-en-us-0.15/`

## Usage

### Basic Speech Recognition
```bash
python speech.py
```



## Files Description

- `speech.py` - Basic speech recognition implementation
- `requirements.txt` - Python dependencies
- `setup_guide.md` - Detailed setup instructions
- `.gitignore` - Git ignore rules

## Model Information

This system uses Vosk speech recognition models with pre-downloaded models:
- Full model: `vosk-model-en-us-0.22/`
- Small model: `vosk-model-small-en-us-0.15/`
