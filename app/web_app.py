from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="AI Support Analyzer",
    description="AI system for analyzing customer support chats",
    version="1.0"
)

app.include_router(router)


@app.get("/")
def health_check():
    return {"status": "ok"}