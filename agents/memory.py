# memory.py — simple in-memory session + memory bank
import time
import uuid
from typing import Dict, Any, List

SESSIONS: Dict[str, Dict[str, Any]] = {}
MEMORY_BANK: Dict[str, List[Dict[str, Any]]] = {}

def create_session(user_id: str) -> str:
    session_id = str(uuid.uuid4())[:8]
    SESSIONS[session_id] = {"user_id": user_id, "created_at": time.time(), "state": {}}
    MEMORY_BANK[session_id] = []
    return session_id

def save_to_memory(session_id: str, item: Dict):
    MEMORY_BANK.setdefault(session_id, []).append(item)

def get_memory(session_id: str, kind: str = None):
    items = MEMORY_BANK.get(session_id, [])
    if kind:
        return [i for i in items if i.get("type") == kind]
    return items
