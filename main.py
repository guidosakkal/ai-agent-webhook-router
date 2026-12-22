from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Literal

app = FastAPI(title="AI Agent Webhook Router", version="1.0.0")


class AgentEvent(BaseModel):
    event_id: str = Field(..., min_length=3)
    event_type: Literal["conversation.completed", "conversation.review_required"]
    customer_name: str
    phone: str
    conversation_id: str
    outcome: Literal["completed", "incomplete", "review_required"]
    summary: Optional[str] = None
    confidence: float = Field(..., ge=0, le=1)


class CRMRecord(BaseModel):
    external_id: str
    contact_name: str
    phone: str
    status: str
    notes: str
    source: str = "ai_voice_agent"


def map_event_to_crm(event: AgentEvent) -> CRMRecord:
    """Transform an AI-agent event into a CRM-friendly record."""
    if event.outcome == "completed" and event.confidence >= 0.8:
        status = "ready_for_follow_up"
    elif event.outcome == "review_required" or event.confidence < 0.8:
        status = "needs_human_review"
    else:
        status = "incomplete"

    notes = event.summary or "No summary provided by the agent."

    return CRMRecord(
        external_id=event.conversation_id,
        contact_name=event.customer_name,
        phone=event.phone,
        status=status,
        notes=notes,
    )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/webhooks/agent", response_model=CRMRecord)
def receive_agent_event(event: AgentEvent):
    """Receive, validate and transform an AI-agent webhook payload."""
    try:
        return map_event_to_crm(event)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
