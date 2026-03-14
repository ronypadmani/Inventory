from pydantic import BaseModel
from datetime import datetime
from app.models.stock_ledger import MovementType

class StockLedgerResponse(BaseModel):
    id: int
    product_id: int
    warehouse_id: int
    movement_type: MovementType
    previous_quantity: int
    quantity: int
    new_quantity: int
    reference_id: int
    created_at: datetime

    class Config:
        orm_mode = True
