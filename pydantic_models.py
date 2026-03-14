from pydantic import BaseModel, Field
from typing import Literal

class TicketAnalysis(BaseModel):
    summary: str = Field(description="Short summary of the issue")
    intent: Literal["shipping", "refund", "access", "damage", "bugs", "thief", "other"]
    priority: Literal["low", "medium", "high"]
    recommended_action: str = Field(description="Best next step")
    draft_reply: str = Field(description="Reply draft for support agent")