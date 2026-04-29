from flask import Flask, render_template, request, send_file, jsonify
from gtts import gTTS
import os
import random

app = Flask(__name__)

# Folder for saving generated speech files
TTS_FOLDER = "tts"
os.makedirs(TTS_FOLDER, exist_ok=True)

def offline_chatbot_reply(message: str, history):
    """
    Very simple, completely free offline chatbot.
    It does NOT call any paid API – it just uses basic Python logic.
    """
    text = (message or "").strip()
    lower = text.lower()

    # Try to react to some common patterns
    if not text:
        return "I didn't catch that. Can you type something?"

    if any(greet in lower for greet in ["hello", "hi", "hey", "good morning", "good evening"]):
        return random.choice([
            "Hello! How can I help you today?",
            "Hi there 👋 What would you like to talk about?",
            "Hey! I'm your simple offline chatbot.",
        ])

    if "your name" in lower:
        return "I'm a simple offline chatbot running inside your Flask app."

    if "help" in lower:
        return "You can ask me simple questions or just chat. I'm not as smart as GPT, but I'm completely free and offline."

    if any(word in lower for word in ["bye", "goodbye", "see you"]):
        return "Goodbye! It was nice chatting with you."

    if any(word in lower for word in ["how are you", "how r u", "how you doing"]):
        return "I'm just code, but I'm running fine! How are you?"

    # Use a tiny bit of history to sound a bit more conversational
    last_user = None
    if history:
        try:
            last_user = (history[-1].get("user") or "").strip()
        except Exception:
            last_user = None

    generic_responses = [
        "That's interesting. Tell me more about it.",
        "I see. Why do you think that?",
        "Got it. What else would you like to discuss?",
        "I'm a simple offline bot, but I'm listening.",
        "Okay. How does that make you feel?",
    ]

    if last_user and last_user != text:
        generic_responses.append(f"Earlier you said: \"{last_user}\". Can you explain a bit more?")

    return random.choice(generic_responses)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/speak", methods=["POST"])
def speak():
    """
    Convert input text to speech and return an audio file (Text → Speech).
    """
    text = request.form.get("text", "").strip()
    if not text:
        return "No text provided", 400

    output_path = os.path.join(TTS_FOLDER, "tts_output.mp3")

    try:
        # Generate speech from text using gTTS (requires internet)
        tts = gTTS(text=text, lang="en")
        tts.save(output_path)
    except Exception as e:
        return f"Error: {e}", 500

    return send_file(output_path, mimetype="audio/mpeg")


@app.route("/chat", methods=["POST"])
def chat():
    """
    Simple AI chatbot endpoint. Expects JSON:
    {
      "message": "user message",
      "history": [{ "user": "...", "bot": "..." }, ...]
    }
    """
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    history = data.get("history") or []

    if not message:
        return jsonify({"reply": "Please type a message."}), 400

    # Build conversation for the model
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI chatbot embedded in a small Flask demo app."
        }
    ]

    for turn in history:
        user_text = (turn.get("user") or "").strip()
        bot_text = (turn.get("bot") or "").strip()
        if user_text:
            messages.append({"role": "user", "content": user_text})
        if bot_text:
            messages.append({"role": "assistant", "content": bot_text})

    messages.append({"role": "user", "content": message})

    # Use the free offline chatbot instead of a paid API
    try:
        reply = offline_chatbot_reply(message, history)
    except Exception as e:
        return jsonify({"reply": f"Offline chatbot error: {e}"}), 500

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
