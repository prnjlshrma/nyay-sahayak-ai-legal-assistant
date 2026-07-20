"""
AI Legal Assistant — Flask application entry point.

Routes:
  GET  /                    Landing page with topic categories & emergency numbers
  GET  /chat                Chat interface (optionally pre-filled from ?topic=<id>)
  POST /api/chat            AJAX endpoint: takes {message, history}, returns {reply}
  GET  /api/emergency       JSON of emergency helpline numbers
"""

from flask import Flask, render_template, request, jsonify

from config import Config
from ai.client import get_legal_response
from data.legal_data import CATEGORIES, EMERGENCY_CONTACTS, DISCLAIMER, get_category

app = Flask(__name__)
app.config.from_object(Config)


@app.route("/")
def index():
    return render_template(
        "index.html",
        categories=CATEGORIES,
        contacts=EMERGENCY_CONTACTS,
        disclaimer=DISCLAIMER,
    )


@app.route("/chat")
def chat():
    topic_id = request.args.get("topic")
    topic = get_category(topic_id) if topic_id else None
    return render_template(
        "chat.html",
        categories=CATEGORIES,
        contacts=EMERGENCY_CONTACTS,
        disclaimer=DISCLAIMER,
        active_topic=topic,
    )


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    history = data.get("history") or []

    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400
    if len(message) > Config.MAX_MESSAGE_LENGTH:
        return jsonify({"error": "Message is too long."}), 400

    # Basic sanitation of history shape — only keep well-formed turns
    clean_history = [
        {"role": turn.get("role"), "content": turn.get("content", "")}
        for turn in history
        if isinstance(turn, dict) and turn.get("role") in ("user", "assistant") and turn.get("content")
    ]

    reply = get_legal_response(message, clean_history)
    return jsonify({"reply": reply})


@app.route("/api/emergency")
def api_emergency():
    return jsonify(EMERGENCY_CONTACTS)


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=Config.DEBUG, host="0.0.0.0", port=5000)
