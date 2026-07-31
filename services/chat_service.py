from database import db
from models.chat import Chat
from models.message import Message
from ai.client import get_legal_response


def process_chat(chat_id, message, history):
    """
    Handles the complete chat workflow.
    """

    # Create a new chat if needed
    if not chat_id:
        chat = Chat(
            title=message[:50]
        )
        db.session.add(chat)

        chat_id = chat.id
    else:
        chat = db.session.get(Chat, chat_id)

    # Save user message
    user_message = Message(
        chat_id=chat.id,
        role="user",
        content=message
    )

    db.session.add(user_message)

    # AI Response
    reply = get_legal_response(message, history)

    # Save assistant response
    assistant_message = Message(
        chat_id=chat.id,
        role="assistant",
        content=reply
    )

    db.session.add(assistant_message)

    db.session.commit()

    return {
        "chat_id": chat.id,
        "reply": reply
    }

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