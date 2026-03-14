from pydantic import BaseModel
from typing import List
from datetime import datetime
from app.models.stock_ledger import MovementType

class ActivityLog(BaseModel):
    id: int
    product_name: str
    warehouse_name: str
    movement_type: MovementType
    quantity_change: int
    created_at: datetime

    class Config:
        orm_mode = True

class DashboardMetrics(BaseModel):
    total_products: int
    total_incoming_stock: int
    total_outgoing_stock: int
    low_stock_items: int
    out_of_stock_items: int
    pending_receipts: int
    pending_deliveries: int
    scheduled_transfers: int
    recent_activity: List[ActivityLog]
