import os
import io
import speech_recognition as sr
import google.generativeai as genai
from dotenv import load_dotenv
from pydub import AudioSegment

load_dotenv()

# Configure Gemini
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY", ""))
model = genai.GenerativeModel("gemini-2.5-flash")


def to_wav_bytes(audio_bytes, filename):
    """Convert any supported audio format to WAV bytes for SpeechRecognition."""
    ext = filename.rsplit(".", 1)[-1].lower()
    if ext in ("opus", "ogg", "mp3", "m4a", "flac"):
        segment = AudioSegment.from_file(io.BytesIO(audio_bytes), format=ext)
        wav_buf = io.BytesIO()
        segment.export(wav_buf, format="wav")
        wav_buf.seek(0)
        return wav_buf
    return io.BytesIO(audio_bytes)


def transcribe_audio(audio_file):
    """Convert uploaded audio file to text using SpeechRecognition."""
    recognizer = sr.Recognizer()
    try:
        audio_bytes = audio_file.read()
        wav_bytes = to_wav_bytes(audio_bytes, audio_file.name)
        audio_data = sr.AudioFile(wav_bytes)
        with audio_data as source:
            audio = recognizer.record(source)
        # recognize_google auto-detects language when no lang is specified
        text = recognizer.recognize_google(audio, language=None)
        return text, None
    except sr.UnknownValueError:
        return None, "Could not understand the audio. Please speak clearly."
    except sr.RequestError as e:
        return None, f"Speech recognition service error: {e}"
    except Exception as e:
        return None, f"Audio processing error: {e}"


def search_with_gemini(query):
    """Send query to Gemini and return structured answer."""
    if not os.environ.get("GOOGLE_API_KEY"):
        return None, "GOOGLE_API_KEY not set in environment variables."

    system_prompt = (
        "You are a multilingual toxic comment classifier. "
        "The input text may be in any language. "
        "Detect the language, classify the comment, and respond in the SAME language as the input. "
        "Respond in this exact format:\n\n"
        "LANGUAGE: <detected language name in English>\n\n"
        "VERDICT: <Toxic or Not Toxic — translated to the input language>\n\n"
        "REASON: <One short sentence explaining why, in the same language as the input>"
    )

    messages = [{"role": "user", "parts": [system_prompt + "\n\nText: " + query]}]

    try:
        response = model.generate_content(messages)
        return response.text, None
    except Exception as e:
        return None, f"Gemini API error: {e}"


def parse_response(raw_text):
    """Parse Gemini toxic classification response."""
    sections = {"language": "", "verdict": "", "reason": ""}
    for line in raw_text.strip().splitlines():
        line = line.strip()
        if line.startswith("LANGUAGE:"):
            sections["language"] = line[len("LANGUAGE:"):].strip()
        elif line.startswith("VERDICT:"):
            sections["verdict"] = line[len("VERDICT:"):].strip()
        elif line.startswith("REASON:"):
            sections["reason"] = line[len("REASON:"):].strip()
    return sections
