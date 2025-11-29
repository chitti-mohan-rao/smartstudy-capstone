# pdf_utils.py — small, readable PDF extraction + chunking helpers
import fitz  # PyMuPDF
from typing import List, Tuple

def extract_text_from_pdf(path: str) -> str:
    """Extract text from all pages of a PDF file."""
    doc = fitz.open(path)
    pages = []
    for p in doc:
        pages.append(p.get_text())
    return "\n".join(pages)

def chunk_text(text: str, chunk_size: int = 300, overlap: int = 50) -> List[Tuple[str,int]]:
    """
    Split text into word chunks.
    Returns list of (chunk_text, index).
    """
    words = text.split()
    chunks = []
    i = 0
    idx = 0
    while i < len(words):
        chunk = words[i:i+chunk_size]
        chunks.append((" ".join(chunk), idx))
        i += chunk_size - overlap
        idx += 1
    return chunks
