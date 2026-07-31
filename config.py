"""
Central configuration for the AI Legal Assistant.
Loads settings from environment variables (via a .env file in development).
"""

from dotenv import load_dotenv
import os

load_dotenv()


class Config:
    DEBUG = True

    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    MODEL = os.getenv(
        "MODEL",
        "llama-3.3-70b-versatile"
    )

    MAX_MESSAGE_LENGTH = 3000
    MAX_HISTORY_TURNS = 10

    SQLALCHEMY_DATABASE_URI = "sqlite:///legal_assistant.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False