from pydantic import BaseModel
from datetime import datetime
from typing import List
from app.models.receipt import ReceiptStatus

class ReceiptItemCreate(BaseModel):
    product_id: int
    quantity: int

class ReceiptCreate(BaseModel):
    items: List[ReceiptItemCreate]

class ReceiptItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int

    class Config:
        orm_mode = True

class ReceiptResponse(BaseModel):
    id: int
    status: ReceiptStatus
    created_at: datetime
    validated_at: datetime | None
    items: List[ReceiptItemResponse] = []

    class Config:
        orm_mode = True
