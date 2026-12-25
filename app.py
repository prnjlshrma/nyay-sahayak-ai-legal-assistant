

"""
AI Legal Assistant - Flask application entry point.

Routes:
    GET  /                    Landing page
    GET  /chat                 Chat interface
    POST /api/chat             Send a message and receive an AI response
    GET  /api/chats            Retrieve all saved conversations
    GET  /api/emergency        Emergency helpline numbers
"""

from flask import Flask, render_template, request, jsonify
from flask_migrate import Migrate

import models

from config import Config
from database import db
from services.chat_service import process_chat, get_all_chats
from data.legal_data import (
    CATEGORIES,
    EMERGENCY_CONTACTS,
    DISCLAIMER,
    get_category
)


# --------------------------------------------------
# Application Configuration
# --------------------------------------------------

app = Flask(__name__)
app.config.from_object(Config)

# Initialize database and migrations
db.init_app(app)
migrate = Migrate(app, db)


# --------------------------------------------------
# Home Route
# --------------------------------------------------

@app.route("/")
def index():
    return render_template(
        "index.html",
        categories=CATEGORIES,
        contacts=EMERGENCY_CONTACTS,
        disclaimer=DISCLAIMER
    )


# --------------------------------------------------
# Chat Interface
# --------------------------------------------------

@app.route("/chat")
def chat():
    topic_id = request.args.get("topic")

    topic = get_category(topic_id) if topic_id else None

    return render_template(
        "chat.html",
        categories=CATEGORIES,
        contacts=EMERGENCY_CONTACTS,
        disclaimer=DISCLAIMER,
        active_topic=topic
    )


# --------------------------------------------------
# Chat API
# --------------------------------------------------

@app.route("/api/chat", methods=["POST"])
def api_chat():

    # Read incoming JSON data
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request. JSON data is required."
        }), 400

    chat_id = data.get("chat_id")
    message = (data.get("message") or "").strip()
    history = data.get("history") or []

    # Validate message
    if not message:
        return jsonify({
            "error": "Message cannot be empty."
        }), 400

    if len(message) > Config.MAX_MESSAGE_LENGTH:
        return jsonify({
            "error": "Message is too long."
        }), 400

    # Validate conversation history
    if not isinstance(history, list):
        return jsonify({
            "error": "Invalid conversation history."
        }), 400

    clean_history = [
        {
            "role": turn.get("role"),
            "content": turn.get("content")
        }
        for turn in history
        if isinstance(turn, dict)
        and turn.get("role") in ("user", "assistant")
        and isinstance(turn.get("content"), str)
        and turn.get("content").strip()
    ]

    # Process the chat and handle AI errors
    try:
        result = process_chat(
            chat_id=chat_id,
            message=message,
            history=clean_history
        )

        return jsonify(result), 200

    except ValueError as e:
        return jsonify({
            "error": str(e)
        }), 404

    except RuntimeError as e:
        app.logger.error("AI service error: %s", e)

        return jsonify({
            "error": str(e)
        }), 502

    except Exception:
        app.logger.exception("Unexpected error while processing chat.")

        return jsonify({
            "error": "An unexpected server error occurred. Please try again."
        }), 500


# --------------------------------------------------
# Retrieve All Saved Chats
# --------------------------------------------------

@app.route("/api/chats", methods=["GET"])
def get_chats():

    try:
        chats = get_all_chats()

        return jsonify(chats), 200

    except Exception:
        app.logger.exception("Failed to retrieve conversations.")

        return jsonify({
            "error": "Unable to retrieve conversations."
        }), 500


# --------------------------------------------------
# Emergency Helpline API
# --------------------------------------------------

@app.route("/api/emergency", methods=["GET"])
def api_emergency():
    return jsonify(EMERGENCY_CONTACTS), 200


# --------------------------------------------------
# 404 Error Handler
# --------------------------------------------------

@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


# --------------------------------------------------
# Application Entry Point
# --------------------------------------------------

if __name__ == "__main__":
    app.run(
        debug=Config.DEBUG,
        host="0.0.0.0",
        port=5000
    )
