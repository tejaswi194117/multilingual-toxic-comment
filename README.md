# Voice Based Intelligent Search System

A college project that lets users search by voice or text, powered by **Google Gemini AI** and built with **Python + Streamlit**.

## Features

- Upload a WAV/AIFF audio file → auto-transcribed to text
- Type a query directly as a fallback
- Gemini AI returns a concise answer, key points, and follow-up suggestions
- Session history with context carried across follow-up queries
- Clean, beginner-friendly codebase (2 source files)

## Project Structure

```
.
├── app.py            # Streamlit UI
├── ai_engine.py      # Speech-to-text + Gemini API logic
├── requirements.txt  # Python dependencies
└── README.md
```

## Setup

### 1. Clone / download the project

```bash
git clone <repo-url>
cd <project-folder>
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **macOS note:** If PyAudio fails to install, run `brew install portaudio` first.

### 4. Set your Gemini API key

Get a free key from [Google AI Studio](https://aistudio.google.com/app/apikey).

```bash
export GOOGLE_API_KEY="your_key_here"   # macOS / Linux
set GOOGLE_API_KEY=your_key_here        # Windows CMD
```

### 5. Run the app

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Usage

1. **Audio tab** — upload a `.wav` or `.aiff` file and click **Transcribe Audio**
2. **Text tab** — type your query directly
3. Click **Search** to get an AI-powered answer
4. View **Key Points** and **Follow-up Suggestions** below the answer
5. Expand **Session History** to review previous queries in the same session

## Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web UI |
| `google-generativeai` | Gemini API client |
| `SpeechRecognition` | Audio-to-text transcription |
| `PyAudio` | Audio stream support |

## Notes

- Audio transcription uses Google's free Speech Recognition API (requires internet)
- Gemini `gemini-1.5-flash` model is used for fast, cost-effective responses
- No data is stored — session history lives only in browser memory
