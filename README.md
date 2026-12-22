# AI Agent Webhook Router

A small FastAPI service that receives events from a conversational AI agent, validates the JSON payload, applies simple business rules, and transforms the result into a CRM-friendly record.

## Purpose and scope

In real AI-agent implementations, the interesting part is not only the conversation itself. The output has to be reliable enough to trigger operational workflows downstream.

This project demonstrates a simple version of that pattern:

1. Receive a webhook from an AI voice or messaging agent.
2. Validate the payload structure.
3. Apply business rules based on outcome and confidence.
4. Transform the event into a clean CRM record.
5. Flag uncertain conversations for human review.

This is an AI-assisted portfolio prototype inspired by my functional work with conversational AI implementations. It demonstrates solution design, structured outputs, business rules, and functional testing. It is not a production service or a live CRM integration. All examples use synthetic data.

## Tech stack

- Python
- FastAPI
- Pydantic
- Pytest

## Project structure

```text
ai-agent-webhook-router/
├── main.py
├── test_main.py
├── sample_event.json
├── requirements.txt
└── README.md
```

## Run locally

Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn main:app --reload
```

Open the interactive API docs:

```text
http://127.0.0.1:8000/docs
```

## Example request

```bash
curl -X POST "http://127.0.0.1:8000/webhooks/agent" \
  -H "Content-Type: application/json" \
  -d @sample_event.json
```

Example response:

```json
{
  "external_id": "conv_123",
  "contact_name": "Jane Doe",
  "phone": "+12025550101",
  "status": "ready_for_follow_up",
  "notes": "Customer completed onboarding successfully.",
  "source": "ai_voice_agent"
}
```

## Run tests

```bash
python -m pytest -q
```

## Production considerations

The endpoint is intentionally unauthenticated for local demonstration and does not store or send records to a real CRM. Do not expose it to the public internet or process real personal data without the appropriate security and privacy controls.

## What I would add next

- Request signature verification for webhook security
- Persistence with PostgreSQL
- Idempotency to avoid duplicate event processing
- Retry / dead-letter handling
- CRM API connector
- Metrics and structured logs
- Support for tool-calling results from voice agents

## Context

I work on conversational AI implementations where voice and messaging agents need to connect to operational systems, CRMs, and structured data workflows. This repository is a compact public example of that implementation pattern.
