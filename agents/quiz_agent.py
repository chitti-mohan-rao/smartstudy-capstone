# quiz_agent.py — placeholder MCQ generator
from memory import get_memory, save_to_memory
import logging
logger = logging.getLogger("quiz_agent")

def run_quiz_agent(session_id: str, num_questions: int = 5):
    summary_entries = get_memory(session_id, "summary")
    if not summary_entries:
        return {"status":"error", "reason":"no_summary"}
    summary = summary_entries[-1]["text"]
    # naive generation
    quiz = []
    for i in range(num_questions):
        q = {
            "id": i+1,
            "question": f"Q{i+1}: What is a main idea from the text?",
            "options": ["A) Idea 1", "B) Idea 2", "C) Idea 3", "D) Idea 4"],
            "answer": "A) Idea 1",
        }
        quiz.append(q)
    save_to_memory(session_id, {"type":"quiz", "quiz": quiz})
    return {"status":"ok", "quiz": quiz}
