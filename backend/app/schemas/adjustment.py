from pydantic import BaseModel
from datetime import datetime

class AdjustmentCreate(BaseModel):
    warehouse_id: int
    product_id: int
    quantity: int  # Diff
    reason: str | None = None

class AdjustmentResponse(BaseModel):
    id: int
    warehouse_id: int
    product_id: int
    quantity: int
    reason: str | None
    created_at: datetime

    class Config:
        orm_mode = True
