# GEMINI Education AI Agent

One FastAPI service, four education agents. Demo data only — no real student data.

| Agent | Endpoint | What it does |
|---|---|---|
| Admission counsellor | `POST /admission` | Understands interest, recommends courses, books visit/call (simulated) |
| Fee / loan | `GET /fee/{student_id}` | Fee status, payment reminder, loan-approval steps |
| Attendance / parent | `GET /attendance/{student_id}` | Weekly attendance report + parent message + delivery plan |
| Voice calling | `POST /voice-simulation` | Simulates outreach/feedback/survey calls, summarises responses |

## Run (Windows)
```powershell
cd gemini-education-agent
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000/docs — try each endpoint there.

Tests: `py -m unittest discover -s tests`

## Design
- Rule-based core in `app/agents.py` behind small functions, so an LLM
  (conversation), TTS/STT (voice) and real DB/CRM can replace each piece
  without changing the API.
- Sample courses/students in `data/sample.json` (fictional).
- Voice calls are simulated; production would use a telephony provider
  (e.g. Twilio/Exotel) + speech models, with consent and DND checks.
