from pydantic import BaseModel
from datetime import datetime
from typing import List
from app.models.delivery import DeliveryStatus

class DeliveryItemCreate(BaseModel):
    product_id: int
    quantity: int

class DeliveryCreate(BaseModel):
    items: List[DeliveryItemCreate]

class DeliveryItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int

    class Config:
        orm_mode = True

class DeliveryResponse(BaseModel):
    id: int
    status: DeliveryStatus
    created_at: datetime
    validated_at: datetime | None
    items: List[DeliveryItemResponse] = []

    class Config:
        orm_mode = True
