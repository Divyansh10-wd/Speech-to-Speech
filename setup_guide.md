# Speech-to-Speech System Setup Guide

This guide will help you set up and run the speech.py script, which implements a complete speech-to-speech system using Vosk (STT) → Ollama (LLM) → ElevenLabs (TTS).

## Prerequisites

- Python 3.7 or higher
- Linux/macOS/Windows with audio support
- Internet connection (for downloading models and API access)

## Step 1: Install Python Dependencies

```bash
# Navigate to the project directory
cd /home/divyansh/Speech

# Install required Python packages
pip install -r requirements.txt
```

## Step 2: Install System Dependencies

### Audio System
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install portaudio19-dev python3-pyaudio

# macOS (using Homebrew)
brew install portaudio

# Windows: PyAudio should install automatically via pip
```

### Audio Player
The script supports two audio players. Install at least one:

```bash
# Ubuntu/Debian - ffplay (recommended)
sudo apt install ffmpeg

# Ubuntu/Debian - mpg123 (alternative)
sudo apt install mpg123

# macOS
brew install ffmpeg
# OR
brew install mpg123

# Windows: Download and install ffmpeg or mpg123
```

## Step 3: Set Up Vosk Speech Recognition Model

The script uses the small English model by default.

If you need to download it:
```bash
# Download small model (lighter, faster)
wget https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
unzip vosk-model-small-en-us-0.15.zip

# OR download larger model (more accurate, slower)
wget https://alphacephei.com/vosk/models/vosk-model-en-us-0.22.zip
unzip vosk-model-en-us-0.22.zip
```

## Step 4: Set Up Ollama (Local LLM)

### Install Ollama
```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows: Download from https://ollama.ai
```

### Download and Run Phi3 Model
```bash
# Pull the phi3 model (used in speech.py)
ollama pull phi3

# Test Ollama is running
curl http://localhost:11434/api/generate -d '{
  "model": "phi3",
  "prompt": "Hello, are you working?",
  "stream": false
}'
```

## Step 5: Set Up ElevenLabs API

### Get API Key
1. Go to https://elevenlabs.io
2. Sign up for an account
3. Get your API key from the dashboard
4. Set the environment variable:

```bash
# Linux/macOS
export ELEVEN_API_KEY="your_actual_api_key_here"

# Windows (Command Prompt)
set ELEVEN_API_KEY=your_actual_api_key_here

# Windows (PowerShell)
$env:ELEVEN_API_KEY="your_actual_api_key_here"
```

### Alternative: Edit speech.py directly
You can also add your API key directly in speech.py (line 23):
```python
ELEVEN_API_KEY = os.getenv("ELEVEN_API_KEY") or "your_actual_api_key_here"
```

## Step 6: Verify Setup

### Test Audio Input
```bash
# Test microphone access
python -c "import sounddevice as sd; print(sd.query_devices())"
```

### Test Vosk Model
```bash
# Quick test of the model
python -c "from vosk import Model; Model('/home/divyansh/Speech/vosk-model-small-en-us-0.15')"
```

### Test Ollama Connection
```bash
# Test Ollama API
curl http://localhost:11434/api/generate -d '{"model": "phi3", "prompt": "test", "stream": false}'
```

## Step 7: Run the Speech System

```bash
# Make speech.py executable (Linux/macOS)
chmod +x speech.py

# Run the system
python speech.py
```

## Usage Instructions

1. **Start the system**: Run `python speech.py`
2. **Speak clearly**: Say something like "Hello, how are you?"
3. **Wait for response**: The system will:
   - Convert speech to text using Vosk
   - Process with Ollama/Phi3
   - Generate speech with ElevenLabs
   - Play the audio response
4. **Continue conversation**: Speak again after hearing the response
5. **Exit**: Press `Ctrl+C` to stop

## Troubleshooting

### Common Issues

**"No module named 'vosk'"**
```bash
pip install vosk
```

**"No module named 'sounddevice'"**
```bash
pip install sounddevice
```

**"Vosk model not found"**
- Check the path in `VOSK_MODEL_PATH` variable
- Ensure the model folder exists and contains model files

**"No audio input device"**
```bash
# List available audio devices
python -c "import sounddevice as sd; print(sd.query_devices())"
```

**"Ollama connection refused"**
- Ensure Ollama is running: `ollama serve`
- Check if phi3 is downloaded: `ollama pull phi3`

**"ElevenLabs error"**
- Check your API key is set correctly
- Verify internet connection
- Check API key permissions on ElevenLabs dashboard

**"No player found"**
- Install ffplay: `sudo apt install ffmpeg` (Ubuntu/Debian)
- Install mpg123: `sudo apt install mpg123` (Ubuntu/Debian)

### Performance Tips

- **Use small model** for faster response (already configured)
- **Close other applications** using microphone
- **Speak clearly** and at normal pace
- **Quiet environment** improves recognition accuracy

### Model Selection

To use the larger, more accurate model:
1. Change `VOSK_MODEL_PATH` in speech.py:
   ```python
   VOSK_MODEL_PATH = "/home/divyansh/Speech/vosk-model-en-us-0.22"
   ```

## Architecture Overview

```
Speech Input → Vosk STT → Text → Ollama LLM → Response → ElevenLabs TTS → Audio Output
```

- **Vosk**: Open-source speech recognition
- **Ollama**: Local LLM (Phi3 model)
- **ElevenLabs**: Cloud text-to-speech service
- **Audio System**: Real-time audio capture and playback

## Support

For issues:
1. Check the troubleshooting section above
2. Verify all services are running (Ollama, internet connection)
3. Check console output for specific error messages
4. Ensure all dependencies are properly installed
