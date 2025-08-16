#!/usr/bin/env python3
"""
speech_to_speech.py
Vosk(STT) -> Ollama HTTP generate (phi3) -> ElevenLabs TTS -> play
Stops listening on silence (~2s)
"""

import os

import json
import queue

import tempfile
import requests
import subprocess
import sounddevice as sd
from vosk import Model, KaldiRecognizer

# ---------- CONFIG ----------
VOSK_MODEL_PATH = "/home/divyansh/Speech/vosk-model-small-en-us-0.15"
SAMPLE_RATE = 16000
BLOCKSIZE = 4000
SILENCE_LIMIT_BLOCKS = 20  # ~2 seconds if blocksize=4000, samplerate=16000

OLLAMA_API = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "phi3"

ELEVEN_API_KEY = os.getenv("ELEVEN_API_KEY") or "sk_049490fa0e890108df51662f1306e0e552322d90339f09f0"
ELEVEN_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"

PLAY_CMDS = [
    ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet"],
    ["mpg123"]
]
# ----------------------------

if not os.path.isdir(VOSK_MODEL_PATH):
    raise SystemExit(f"Vosk model not found at {VOSK_MODEL_PATH}.")

model = Model(VOSK_MODEL_PATH)

def find_player_cmd():
    for cmd in PLAY_CMDS:
        try:
            subprocess.run([cmd[0], "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return cmd
        except Exception:
            continue
    return None

PLAYER_CMD = find_player_cmd()
if PLAYER_CMD is None:
    print("⚠ No player found (ffplay/mpg123). Install one for playback.")

# ---------- Ollama ----------
def ask_ollama(prompt: str) -> str:
    payload = {"model": OLLAMA_MODEL, "prompt": prompt, "stream": False}
    try:
        r = requests.post(OLLAMA_API, json=payload, timeout=60)
        r.raise_for_status()
        return r.json().get("response", "").strip()
    except Exception as e:
        print("Ollama error:", e)
        return "Sorry, I couldn't think right now."

# ---------- ElevenLabs ----------
def eleven_tts_to_file(text: str) -> str:
    if not ELEVEN_API_KEY:
        raise RuntimeError("ELEVEN_API_KEY not set")
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVEN_VOICE_ID}"
    headers = {"xi-api-key": ELEVEN_API_KEY, "Content-Type": "application/json"}
    body = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
    }
    try:
        with requests.post(url, headers=headers, json=body, stream=True, timeout=60) as resp:
            resp.raise_for_status()
            tf = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
            for chunk in resp.iter_content(chunk_size=8192):
                tf.write(chunk)
            tf.close()
            return tf.name
    except Exception as e:
        print("ElevenLabs error:", e)
        return None

def play_audio(path: str):
    if not path or not os.path.isfile(path):
        return
    if PLAYER_CMD:
        cmd = PLAYER_CMD[:] + [path]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(path)

# ---------- Listen until silence ----------
def listen_once():
    rec = KaldiRecognizer(model, SAMPLE_RATE)
    rec.SetWords(True)
    silence_blocks = 0
    audio_q = queue.Queue()

    def audio_callback(indata, frames, time_info, status):
        audio_q.put(bytes(indata))

    with sd.RawInputStream(samplerate=SAMPLE_RATE, blocksize=BLOCKSIZE,
                           dtype='int16', channels=1, callback=audio_callback):
        print("🎙 Listening...")
        while True:
            data = audio_q.get()
            if rec.AcceptWaveform(data):
                result = json.loads(rec.Result())
                text = result.get("text", "").strip()
                if text:
                    return text
            else:
                partial = json.loads(rec.PartialResult()).get("partial", "").strip()
                if partial:
                    print(f"\rListening: {partial}", end="", flush=True)
                    silence_blocks = 0
                else:
                    silence_blocks += 1
                    if silence_blocks > SILENCE_LIMIT_BLOCKS:
                        final_text = json.loads(rec.FinalResult()).get("text", "").strip()
                        return final_text

# ---------- Main loop ----------
if __name__ == "__main__":
    try:
        while True:
            user_text = listen_once()
            if not user_text:
                continue
            print("\nUser:", user_text)

            reply = ask_ollama(user_text)
            print("AI:", reply)

            tts_path = eleven_tts_to_file(reply)
            play_audio(tts_path)

    except KeyboardInterrupt:
        print("\nExiting...")
