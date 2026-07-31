
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey
from app.database import Base
from app.models.user import new_id


class AIResponse(Base):
    __tablename__ = "ai_responses"

    ai_response_id = Column(String(36), primary_key=True, default=new_id)
    user_id = Column(String(36), ForeignKey("users.user_id"), nullable=False)

    risk_id = Column(String(36), ForeignKey("risk_results.risk_id"), nullable=True)

    user_message = Column(Text, nullable=True)  
    ai_response = Column(Text, nullable=False)
    response_time = Column(DateTime, default=datetime.utcnow, nullable=False)
