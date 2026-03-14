from pydantic import BaseModel
from datetime import datetime

class WarehouseBase(BaseModel):
    name: str
    location: str | None = None

class WarehouseCreate(WarehouseBase):
    pass

class WarehouseResponse(WarehouseBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
