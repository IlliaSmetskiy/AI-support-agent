from fastapi import APIRouter
from app.schemas import ChatRequest, AnalysisResponse
from app.services import analyze_chat

router = APIRouter()


@router.post("/analyze", response_model=AnalysisResponse)
def analyze(request: ChatRequest):
    result = analyze_chat(request.chat)
    return result