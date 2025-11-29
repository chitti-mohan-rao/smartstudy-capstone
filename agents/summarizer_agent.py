# summarizer_agent.py — naive summarizer (replace with LLM calls later)
from memory import get_memory, save_to_memory
import logging
logger = logging.getLogger("summarizer_agent")

def run_summarizer(session_id: str):
    entries = get_memory(session_id, "pdf_chunks")
    if not entries:
        return {"status":"error", "reason":"no_chunks"}
    chunks = entries[-1]["chunks"]
    summary = "\n\n".join([c for c, _ in chunks[:6]])
    save_to_memory(session_id, {"type":"summary", "text": summary})
    return {"status":"ok", "summary": summary}
