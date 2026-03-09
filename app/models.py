from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class NumberLogBase(BaseModel):
    value: int = Field(..., description="數值內容")

class NumberLogCreate(NumberLogBase):
    pass

class NumberLog(NumberLogBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class SummaryResponse(BaseModel):
    total_count: int
    danger_count: int
    latest_value: Optional[int] = None
    latest_status: Optional[str] = None

class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None
