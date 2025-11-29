# main.py — FastAPI backend (simple, human-friendly)
import os
from pathlib import Path
from typing import Dict
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pdf_utils import extract_text_from_pdf, chunk_text
from sentence_transformers import SentenceTransformer
import numpy as np

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# small local embedding model
MODEL = SentenceTransformer("all-MiniLM-L6-v2")

# in-memory stores (prototype)
FILE_CHUNKS: Dict[str, list] = {}
EMBEDDINGS: Dict[str, list] = {}
SUMMARIES: Dict[str, str] = {}

def cosine_sim(a: np.ndarray, b: np.ndarray):
    return float((a @ b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-10))

@app.get("/")
def root():
    return {"message": "SmartStudy backend running"}

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    """Upload a PDF, extract text, chunk it, compute embeddings."""
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file")
    file_id = os.urandom(6).hex()
    path = UPLOAD_DIR / f"{file_id}.pdf"
    with open(path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_pdf(str(path))
    chunks = chunk_text(text)
    if not chunks:
        raise HTTPException(status_code=400, detail="No text extracted from PDF")
    FILE_CHUNKS[file_id] = chunks

    texts = [c for c, _ in chunks]
    vectors = MODEL.encode(texts, convert_to_numpy=True)
    EMBEDDINGS[file_id] = vectors.tolist()

    return {"file_id": file_id, "num_chunks": len(chunks)}

@app.post("/generate/notes")
async def generate_notes(payload: Dict):
    """Return a simple extractive summary (first few chunks)."""
    file_id = payload.get("file_id")
    if not file_id or file_id not in FILE_CHUNKS:
        raise HTTPException(status_code=400, detail="Invalid file_id")
    first = FILE_CHUNKS[file_id][:6]
    summary = "\n\n".join([t for t, _ in first])[:2000]
    SUMMARIES[file_id] = summary
    return {"summary": summary}

@app.post("/generate/quiz")
async def generate_quiz(payload: Dict):
    """Return placeholder MCQs based on summary."""
    file_id = payload.get("file_id")
    n = int(payload.get("num_questions", 5))
    if not file_id or file_id not in FILE_CHUNKS:
        raise HTTPException(status_code=400, detail="Invalid file_id")
    summary = SUMMARIES.get(file_id) or ("\n\n".join([t for t,_ in FILE_CHUNKS[file_id][:6]])[:2000])
    # placeholder quiz — replace with LLM generation if desired
    quiz = []
    for i in range(n):
        quiz.append({
            "question": f"Sample question {i+1}: Which statement matches the content?",
            "options": ["A) Option 1", "B) Option 2", "C) Option 3", "D) Option 4"],
            "answer": "A) Option 1",
            "explanation": "Placeholder explanation."
        })
    return {"quiz": quiz}

@app.post("/qa")
async def qa(payload: Dict):
    """Simple retrieval-based QA: find top-3 similar chunks and return them."""
    file_id = payload.get("file_id")
    query = payload.get("query")
    if not file_id or file_id not in FILE_CHUNKS or not query:
        raise HTTPException(status_code=400, detail="Invalid request")
    q_vec = MODEL.encode([query], convert_to_numpy=True)[0]
    vectors = np.array(EMBEDDINGS[file_id])
    sims = [cosine_sim(q_vec, v) for v in vectors]
    top_idxs = np.argsort(sims)[-3:][::-1]
    snippets = [FILE_CHUNKS[int(i)][0] for i in top_idxs]
    return {"answer": "\n\n".join(snippets), "sources": [int(i) for i in top_idxs.tolist()]}
