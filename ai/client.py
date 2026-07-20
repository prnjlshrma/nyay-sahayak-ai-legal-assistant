"""
Wraps calls to the Anthropic API and encodes the "legal persona" of the
assistant: how it should structure answers, what law it should reference,
and the safety/scope boundaries it must respect.
"""

from config import Config
from groq import Groq
from ai.prompts import SYSTEM_PROMPT

client = None

if Config.GROQ_API_KEY:
    client = Groq(api_key=Config.GROQ_API_KEY)


def get_legal_response(message: str, history: list[dict]) -> str:

    if not Config.GROQ_API_KEY:
        return (
            "⚠️ GROQ_API_KEY is missing. "
            "Please configure your .env file."
        )

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(
        history[-(Config.MAX_HISTORY_TURNS * 2):]
    )

    messages.append(
        {
            "role": "user",
            "content": message
        }
    )

    try:

        response = client.chat.completions.create(
            model=Config.MODEL,
            messages=messages,
            temperature=0.3,
            max_completion_tokens=1400
        )

        return (
        response.choices[0].message.content
        or "I couldn't generate a legal response. Please try again."
        )

    except Exception as e:

        print(f"Groq Error: {e}")

        return (
            "⚠️ Unable to generate a response. "
            "Please try again."
        )