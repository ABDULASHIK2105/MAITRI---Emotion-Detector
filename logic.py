import torch
from transformers import pipeline
import whisper
import sounddevice as sd
import soundfile as sf
import pyttsx3
import os

# ---------- Load All Models ----------
print("⏳ Loading models...")
sentiment_model = pipeline("sentiment-analysis")
whisper_model = whisper.load_model("base")
print("✅ Models loaded successfully!\n")


# ---------- Record Microphone (Python 3.12+ Safe) ----------
def record_audio(filename="input.wav", duration=5, fs=16000):
    try:
        print("🎤 Recording started...")

        # Record audio
        audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()

        # Save to WAV
        sf.write(filename, audio, fs)

        print("🎤 Recording complete, file saved!")
        return filename, None

    except Exception as e:
        return None, f"Recording Error: {e}"


# ---------- Whisper Transcription ----------
def transcribe_audio(filename):
    if not os.path.exists(filename):
        return "", "Audio file not found"

    try:
        result = whisper_model.transcribe(filename, language="en")
        text = result.get("text", "").strip()

        if text == "":
            return "", "No speech detected"

        return text, None

    except Exception as e:
        return "", f"Transcription Error: {e}"


# ---------- Sentiment Detection ----------
def analyze_sentiment(text):
    try:
        if not text:
            return "neutral", 0.0

        result = sentiment_model(text)[0]
        return result["label"], round(result["score"], 3)

    except Exception as e:
        return "error", 0.0


# ---------- Offline Speech Output ----------
def speak_output(text):
    try:
        engine = pyttsx3.init()
        engine.setProperty("rate", 160)
        engine.say(text)
        engine.runAndWait()

    except Exception as e:
        print(f"TTS Error: {e}")
