from pydantic import BaseModel
from datetime import datetime
from app.models.transfer import TransferStatus

class TransferCreate(BaseModel):
    source_warehouse_id: int
    dest_warehouse_id: int
    product_id: int
    quantity: int

class TransferResponse(BaseModel):
    id: int
    source_warehouse_id: int
    dest_warehouse_id: int
    product_id: int
    quantity: int
    status: TransferStatus
    created_at: datetime
    validated_at: datetime | None

    class Config:
        orm_mode = True
