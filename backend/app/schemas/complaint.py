from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ComplaintCreate(BaseModel):
    order_id: Optional[int] = None
    customer_name: str = Field(max_length=50)
    customer_phone: str = Field(max_length=20)
    channel: str = Field("phone", max_length=20)          # DB 칸이 20자 — 넘으면 저장 오류가 났다
    content: str = Field(min_length=1, max_length=5000)


class ComplaintUpdate(BaseModel):
    status: Optional[str] = Field(None, max_length=20)
    handler_id: Optional[int] = None
    result: Optional[str] = Field(None, max_length=5000)
    result_channel: Optional[str] = Field(None, max_length=20)


class ComplaintOut(BaseModel):
    id: int
    order_id: Optional[int] = None
    customer_name: str
    customer_phone: str
    channel: str
    content: str
    status: str
    handler_id: Optional[int] = None
    result: Optional[str] = None
    result_channel: Optional[str] = None
    created_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True
