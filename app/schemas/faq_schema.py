import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

class FaqCreate(BaseModel):
    question: str = Field(min_length=1, max_length=300)
    answer: str = Field(min_length=1, max_length=5000)
    sort_order: int = 0

class FaqUpdate(BaseModel):
    question: str | None = Field(default=None, min_length=1, max_length=300)
    answer: str | None = Field(default=None, min_length=1, max_length=5000)
    sort_order: int | None = None

class FaqResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    faq_id: uuid.UUID
    question: str
    answer: str
    sort_order: int
    created_at: datetime
    updated_at: datetime
