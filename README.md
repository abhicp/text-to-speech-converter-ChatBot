# 🗣️ Speech & Chatbot Playground

A lightweight Flask web app that combines **Text-to-Speech** conversion and an **offline AI chatbot** in a single clean interface.

---

## Features

- **Text to Speech** — Type any text and instantly hear it spoken aloud using Google Text-to-Speech (gTTS). The generated audio plays directly in the browser.
- **Offline Chatbot** — Chat with a simple, privacy-friendly bot that runs entirely within your app — no external API calls or paid services required.
- **Responsive UI** — Clean, mobile-friendly frontend with smooth navigation between sections.

---

## Project Structure

```
speech_project_mic/
├── app.py                  # Flask application and route definitions
├── static/
│   └── style.css           # Stylesheet
├── templates/
│   ├── index.html          # Main page (TTS + chatbot UI)
│   └── result.html         # Transcription result display page
└── tts/
    └── tts_output.mp3      # Generated speech output (auto-created)
```

---

## Getting Started

### Prerequisites

- Python 3.8+
- Internet connection (required for gTTS to generate audio)

### Installation

1. **Clone or download** this repository.

2. **Install dependencies:**

   ```bash
   pip install flask gtts
   ```

3. **Run the app:**

   ```bash
   python app.py
   ```

4. **Open your browser** and visit:

   ```
   http://127.0.0.1:5000
   ```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET`  | `/`      | Renders the main page |
| `POST` | `/speak` | Converts submitted text to an MP3 audio file |
| `POST` | `/chat`  | Returns a chatbot reply given a message and conversation history |

### `/speak`
Accepts `application/x-www-form-urlencoded` with a `text` field. Returns an `audio/mpeg` file.

### `/chat`
Accepts JSON:
```json
{
  "message": "Hello!",
  "history": [
    { "user": "Hi", "bot": "Hey there!" }
  ]
}
```
Returns:
```json
{ "reply": "Hello! How can I help you today?" }
```

---

## Notes

- The chatbot is fully offline and rule-based — it does not use any paid LLM API.
- gTTS requires an internet connection to generate audio. The output is saved to `tts/tts_output.mp3` and served directly to the browser.
- Running in `debug=True` mode is suitable for local development only. Disable it before deploying to production.

---

## Tech Stack

- **Backend:** Python, Flask
- **Text-to-Speech:** [gTTS](https://pypi.org/project/gTTS/)
- **Frontend:** HTML, CSS, Vanilla JavaScript
  
