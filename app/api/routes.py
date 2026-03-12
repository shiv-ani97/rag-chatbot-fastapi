from fastapi import APIRouter
from app.services.rag_service import ask_question

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

@router.get("/chat")
def chat(q: str):
    answer = ask_question(q)
    return {"answer": answer}