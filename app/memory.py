
from app.prompts import SYSTEM_PROMPT


MAX_HISTORY_MESSAGES = 20

conversation_history = []


def add_message(role: str, content: str) -> None:
    conversation_history.append({
        "role": role,
        "content": content
    })

    if len(conversation_history) > MAX_HISTORY_MESSAGES:
        del conversation_history[:-MAX_HISTORY_MESSAGES]


def get_messages() -> list:
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + conversation_history


def clear_history() -> None:
    conversation_history.clear()
