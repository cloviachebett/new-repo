"""
models/ai_response.py

This file describes the "ai_responses" table.
Each row is ONE exchange between a user and the AI chatbot
(one question, or none, plus one answer).
"""

from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from app.database import Base
from app.models.user import new_id


class AIResponse(Base):
    __tablename__ = "ai_responses"

    ai_response_id = Column(String(36), primary_key=True, default=new_id)
    user_id = Column(String(36), ForeignKey("users.user_id"), nullable=False)

    # risk_id is OPTIONAL. A mother can chat with the AI any time —
    # she doesn't need to have just completed a risk assessment.
    # When it IS filled in, it links this chat message to a specific
    # assessment so the AI's answer can be personalized to her risk level.
    risk_id = Column(String(36), ForeignKey("risk_results.risk_id"), nullable=True)

    user_message = Column(Text, nullable=True)  # optional: she might just be reading, not asking
    ai_response = Column(Text, nullable=False)
    response_time = Column(DateTime, default=datetime.utcnow, nullable=False)
