# pdf_agent.py — wrapper that uses backend/pdf_utils when available
from pdf_utils import extract_text_from_pdf, chunk_text
from memory import save_to_memory
import logging

logger = logging.getLogger("pdf_agent")

def run_pdf_agent(session_id: str, pdf_path: str):
    logger.info(f"[PDF Agent] processing {pdf_path}")
    text = extract_text_from_pdf(pdf_path)
    chunks = chunk_text(text)
    # store chunks in memory
    save_to_memory(session_id, {"type":"pdf_chunks", "chunks": chunks})
    return {"status":"ok", "num_chunks": len(chunks)}
