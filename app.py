"""
AI Legal Assistant — Flask application entry point.

Routes:
  GET  /                    Landing page with topic categories & emergency numbers
  GET  /chat                Chat interface (optionally pre-filled from ?topic=<id>)
  POST /api/chat            AJAX endpoint: takes {message, history}, returns {reply}
  GET  /api/emergency       JSON of emergency helpline numbers
"""

from services.chat_service import process_chat, get_all_chats
from flask import Flask, render_template, request, jsonify
import models
from config import Config
from data.legal_data import CATEGORIES, EMERGENCY_CONTACTS, DISCLAIMER, get_category
from database import db
from flask_migrate import Migrate


app = Flask(__name__)
app.config.from_object(Config)


db.init_app(app)
migrate = Migrate(app, db)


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

    chat_id = data.get("chat_id")
    message = (data.get("message") or "").strip()
    history = data.get("history") or []

    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400

    if len(message) > Config.MAX_MESSAGE_LENGTH:
        return jsonify({"error": "Message is too long."}), 400

    # Keep only valid conversation history
    clean_history = [
        {
            "role": turn.get("role"),
            "content": turn.get("content")
        }
        for turn in history
        if isinstance(turn, dict)
        and turn.get("role") in ("user", "assistant")
        and turn.get("content")
    ]

    result = process_chat(
        chat_id=chat_id,
        message=message,
        history=clean_history
    )

    return jsonify(result)


@app.route("/api/chats", methods=["GET"])
def get_chats():
    return jsonify(get_all_chats())


@app.route("/api/emergency")
def api_emergency():
    return jsonify(EMERGENCY_CONTACTS)


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=Config.DEBUG, host="0.0.0.0", port=5000)
