

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schema.ai_response import AIResponseCreate, AIResponseRead
from app.services import ai_response as ai_service

router = APIRouter(prefix="/ai-responses", tags=["AI Chatbot"])


@router.post("/", response_model=AIResponseRead)
def send_message(payload: AIResponseCreate, db: Session = Depends(get_db)):
    return ai_service.send_message(db, payload)


@router.get("/user/{user_id}", response_model=list[AIResponseRead])
def get_conversation(user_id: str, db: Session = Depends(get_db)):
    return ai_service.get_conversation_for_user(db, user_id)
