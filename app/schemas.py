from pydantic import BaseModel
from typing import Dict, Any


class ChatRequest(BaseModel):
    chat: Dict[str, Any]


class AnalysisResponse(BaseModel):
    chat_id: str
    summary: str
    global_intent: str
    problem: str
    priority: str
    client_mood: str
    hidden_dissatisfaction: str
    recommended_action: str
    draft_reply: str