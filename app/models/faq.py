import uuid
from sqlalchemy import func, Column, String, Text, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from app.core.database.database import Base

class Faqs(Base):
    __tablename__ = "faqs"

    faq_id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    question = Column(String, nullable=False)
    answer = Column(Text, nullable=False)
    sort_order = Column(Integer, nullable=False, server_default="0")
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=False, server_default=func.now(), onupdate=func.now())
