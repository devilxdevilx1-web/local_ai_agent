import json
import os
from datetime import datetime

SESSIONS_DIR = "memory/sessions"
MAX_MESSAGES = 20  # Keep only the last 20 messages per session to save memory


def _get_session_file(session_id: str) -> str:
    """Build the file path for a session's JSON file."""
    os.makedirs(SESSIONS_DIR, exist_ok=True)
    return os.path.join(SESSIONS_DIR, f"{session_id}.json")


def load_history(session_id: str) -> list:
    """
    Load the chat history for a session.
    Returns a list of message dicts: [{'role': 'user', 'content': '...'}, ...]
    """
    filepath = _get_session_file(session_id)

    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("messages", [])
    except (json.JSONDecodeError, IOError):
        return []


def save_message(session_id: str, role: str, content: str):
    """
    Add a single message to the session's chat history.
    
    role    - 'user' or 'assistant'
    content - the message text
    """
    filepath = _get_session_file(session_id)

    # Load existing history
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, IOError):
            data = {"session_id": session_id, "created": datetime.now().isoformat(), "messages": []}
    else:
        data = {
            "session_id": session_id,
            "created": datetime.now().isoformat(),
            "messages": []
        }

    # Add the new message
    data["messages"].append({
        "role": role,
        "content": content,
        "timestamp": datetime.now().isoformat()
    })

    # Trim to the last MAX_MESSAGES to avoid huge files
    if len(data["messages"]) > MAX_MESSAGES:
        data["messages"] = data["messages"][-MAX_MESSAGES:]

    data["last_updated"] = datetime.now().isoformat()

    # Save back to file
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get_context_for_llm(session_id: str) -> list:
    """
    Return history in the format that Ollama expects:
    [{'role': 'user', 'content': '...'}, {'role': 'assistant', 'content': '...'}]
    """
    history = load_history(session_id)
    # Only include role and content (not our internal timestamp)
    return [{"role": m["role"], "content": m["content"]} for m in history]


def clear_history(session_id: str):
    """Delete a session's history file."""
    filepath = _get_session_file(session_id)
    if os.path.exists(filepath):
        os.remove(filepath)


def list_sessions() -> list:
    """Return a list of all session IDs that have saved history."""
    if not os.path.exists(SESSIONS_DIR):
        return []
    files = os.listdir(SESSIONS_DIR)
    return [f.replace(".json", "") for f in files if f.endswith(".json")]