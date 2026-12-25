
from config import Config
from groq import Groq
from ai.prompts import SYSTEM_PROMPT


client = None

if Config.GROQ_API_KEY:
    client = Groq(api_key=Config.GROQ_API_KEY)


def get_legal_response(message: str, history: list[dict]) -> str:

    if not Config.GROQ_API_KEY or client is None:
        raise RuntimeError("GROQ_API_KEY is missing. Check your .env file.")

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

        reply = response.choices[0].message.content

        if not reply:
            raise RuntimeError("Groq returned an empty response.")

        return reply

    except Exception as e:
        print(f"Groq API Error: {type(e).__name__}: {e}")
        raise RuntimeError("Unable to generate an AI response.") from e
