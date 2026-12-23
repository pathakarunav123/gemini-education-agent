"""Run: uvicorn app.main:app --reload  Docs: http://127.0.0.1:8000/docs"""
from fastapi import FastAPI
from pydantic import BaseModel

from .agents import admission_counsellor, attendance_report, fee_agent, voice_call_simulation

app = FastAPI(title="GEMINI Education AI Agent")


class Chat(BaseModel):
    message: str


class VoiceSim(BaseModel):
    purpose: str = "outreach"
    responses: list[str] = []


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/admission")
def admission(req: Chat):
    return admission_counsellor(req.message)


@app.get("/fee/{student_id}")
def fee(student_id: str):
    return fee_agent(student_id)


@app.get("/attendance/{student_id}")
def attendance(student_id: str):
    return attendance_report(student_id)


@app.post("/voice-simulation")
def voice(req: VoiceSim):
    return voice_call_simulation(req.purpose, req.responses)
