"""Four education agents, rule-based core (LLM-swappable). No real data."""
import json
from pathlib import Path

DATA = json.loads((Path(__file__).parent.parent / "data" / "sample.json").read_text())


def admission_counsellor(message: str) -> dict:
    msg = message.lower()
    matches = [c for c in DATA["courses"] if any(k in msg for k in c["keywords"])]
    if "visit" in msg or "book" in msg:
        return {"reply": "Campus visit booked (simulated). A counsellor will call to confirm the slot.",
                "action": "book_visit", "courses": matches}
    if matches:
        names = ", ".join(f"{c['name']} ({c['duration']}, Rs {c['fee_per_year']}/year)" for c in matches)
        return {"reply": f"Based on your interest, consider: {names}. Want me to book a campus visit or counsellor call?",
                "action": "recommend", "courses": matches}
    return {"reply": "Tell me your interest (e.g. AI/coding, business, data) and I will recommend courses.",
            "action": "clarify", "courses": []}


def fee_agent(student_id: str) -> dict:
    s = next((x for x in DATA["students"] if x["id"] == student_id), None)
    if not s:
        return {"error": "student not found (demo data only)"}
    pending = s["fee_due"] - s["fee_paid"]
    if pending <= 0:
        return {"student": s["name"], "pending": 0, "reminder": None, "loan_steps": []}
    return {"student": s["name"], "pending": pending,
            "reminder": f"Reminder: Rs {pending} fee pending for {s['course']}. Please pay via the student portal.",
            "loan_steps": ["1. Collect income proof + admission letter",
                           "2. Apply via bank/education-loan portal",
                           "3. Upload sanction letter to the fee desk",
                           "4. Disbursal is credited directly to the institute"]}


def attendance_report(student_id: str) -> dict:
    s = next((x for x in DATA["students"] if x["id"] == student_id), None)
    if not s:
        return {"error": "student not found (demo data only)"}
    present, total = sum(s["attendance"]), len(s["attendance"])
    pct = round(100 * present / total, 1)
    return {"student": s["name"], "present": present, "total_days": total, "percent": pct,
            "parent_message": f"Weekly update: {s['name']} attended {present}/{total} days ({pct}%).",
            "delivery": "Simulated WhatsApp/SMS/email to parent every Monday 9am"}


def voice_call_simulation(purpose: str, responses: list[str]) -> dict:
    script = {"outreach": "Hello, calling from the institute about admissions. Are you interested?",
              "feedback": "Hello, how was your campus experience?",
              "survey": "Hello, a quick 2-question survey."}.get(purpose, "Hello from the institute.")
    positive = sum(1 for r in responses if any(w in r.lower() for w in ["yes", "good", "interested", "great"]))
    return {"script": script, "calls_simulated": len(responses), "positive": positive,
            "summary": f"{positive}/{len(responses)} positive responses for {purpose} (simulated, no real calls)"}
