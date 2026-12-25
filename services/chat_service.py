
from database import db
from models.chat import Chat
from models.message import Message
from ai.client import get_legal_response


def process_chat(chat_id, message, history):
    """
    Creates or retrieves a chat, generates an AI response,
    and saves both messages in the database.
    """

    try:
        # Step 1: Create a new chat or retrieve an existing one
        if not chat_id:
            chat = Chat(title=message[:50])
            db.session.add(chat)

            # Generate the database ID before creating messages
            db.session.flush()

        else:
            chat = db.session.get(Chat, int(chat_id))

            if chat is None:
                raise ValueError("Chat not found.")

        # Step 2: Generate the AI response
        reply = get_legal_response(message, history)

        # Step 3: Create the user's message
        user_message = Message(
            chat_id=chat.id,
            role="user",
            content=message
        )

        # Step 4: Create the assistant's message
        assistant_message = Message(
            chat_id=chat.id,
            role="assistant",
            content=reply
        )

        # Step 5: Add both messages to the database
        db.session.add_all([user_message, assistant_message])

        # Step 6: Save everything
        db.session.commit()

        return {
            "chat_id": chat.id,
            "reply": reply
        }

    except Exception:
        db.session.rollback()
        raise


def get_all_chats():
    chats = Chat.query.order_by(Chat.created_at.desc()).all()

    return [
        {
            "id": chat.id,
            "title": chat.title,
            "created_at": chat.created_at.strftime("%d %b %Y")
        }
        for chat in chats
    ]
