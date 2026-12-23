import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI

app = Flask(__name__)

CORS(app, resources={
    r"/chat": {
        "origins": "https://ayanshkedia.github.io"
    }
})

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

@app.route("/")
def home():
    return "JARVIS AI Brain is online!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    message = data.get("message", "").strip()

    if not message:
        return jsonify({"error": "Please enter a message"}), 400

    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions=(
                "You are JARVIS, a polite, intelligent and calm AI assistant. "
                "Speak naturally and clearly. Support English, Hindi and "
                "other Indian languages. Keep answers useful and concise."
            ),
            input=message
        )

        return jsonify({"reply": response.output_text})

    except Exception:
        app.logger.exception("AI request failed")
        return jsonify({
            "error": "JARVIS could not connect to its AI brain."
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
