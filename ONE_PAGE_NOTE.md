# One-page note — GEMINI Education AI Agent
<!-- TODO Somu: rewrite in your own words before submitting -->

**Design choices.** One FastAPI service with four agents (admission
counsellor, fee/loan, attendance/parent report, voice-call simulation)
sharing demo data. The core is deliberately rule-based and dependency-light
so it runs anywhere and each agent is a small function an LLM, speech
models, or a real CRM/DB can replace without API changes. Voice is
simulated with scripts + response summarisation; no real calls or data.

**Limitations.** Keyword matching misses paraphrases; no real telephony,
payments, auth, or persistence; attendance/fee data is fictional; parent
delivery (WhatsApp/SMS) is described, not integrated.

**Cost per session (estimate).** Rule-based demo: ~zero marginal cost.
Production with an LLM + TTS/STT + telephony: roughly Rs 2-8 per
text session and Rs 5-15 per 2-minute voice call, depending on provider —
to be validated with real pricing before launch.

**Next steps.** LLM conversation with course RAG, real voice via a
telephony provider with consent/DND compliance, CRM + fee-portal
integration, parent messaging integration, analytics dashboard, and
human handoff when confidence is low.
