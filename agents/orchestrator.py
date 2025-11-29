"""orchestrator.py — coordinates agents (sequential A2A demo)

Run as:
    python orchestrator.py
This will simulate: create session -> pdf_agent -> summarizer -> quiz_agent
"""
import logging, time
from memory import create_session, get_memory
from pdf_agent import run_pdf_agent
from summarizer_agent import run_summarizer
from quiz_agent import run_quiz_agent

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("orchestrator")

def orchestrate_demo(pdf_path: str = "sample.pdf"):
    session = create_session("demo_user")
    logger.info(f"Created session {session}")

    logger.info("Running PDF Agent...")
    pdf_res = run_pdf_agent(session, pdf_path)
    time.sleep(0.5)

    logger.info("Running Summarizer Agent...")
    sum_res = run_summarizer(session)
    time.sleep(0.3)

    logger.info("Running Quiz Agent...")
    quiz_res = run_quiz_agent(session, num_questions=4)

    memory = get_memory(session)
    return {"session": session, "pdf_res": pdf_res, "summary_res": sum_res, "quiz_res": quiz_res, "memory": memory}

if __name__ == "__main__":
    out = orchestrate_demo()
    print("\n--- ORCHESTRATOR OUTPUT ---")
    print(out)
