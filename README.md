# SmartStudy — Multi-Agent PDF Study Notes & Quiz Generator

This repository contains a minimal, human-friendly prototype and local ADK-style agents.

Structure:
- backend/  — FastAPI backend (PDF ingestion, notes, quiz, QA)
- frontend/ — React frontend (upload UI)
- agents/   — Local multi-agent orchestrator + agents (PDF -> summary -> quiz)

## Quick local run

### Backend
```bash
cd smartstudy-capstone/backend
python3 -m venv venv
# macOS / Linux:
source venv/bin/activate
# Windows (PowerShell):
# .\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Open http://127.0.0.1:8000/ to verify.

### Frontend
```bash
cd smartstudy-capstone/frontend
# If not created, run: npx create-react-app frontend (one-time)
npm install
# For local dev:
npm start
```
Open http://localhost:3000

### Agents (demo)
```bash
cd smartstudy-capstone/agents
python orchestrator.py
```

## Deployment (short)
- Frontend → Vercel (recommended) or GitHub Pages
- Backend → Render or Cloud Run
- Agents → run locally or deploy to Vertex AI Agent Engine (advanced)
