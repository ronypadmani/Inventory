from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.warehouse import WarehouseCreate, WarehouseResponse
from app.services.warehouse import WarehouseService
from app.auth.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/warehouses", tags=["warehouses"])

@router.post("/", response_model=WarehouseResponse, status_code=status.HTTP_201_CREATED)
def create_warehouse(warehouse: WarehouseCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return WarehouseService.create_warehouse(db=db, warehouse=warehouse)

@router.get("/", response_model=List[WarehouseResponse])
def read_warehouses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return WarehouseService.get_warehouses(db, skip=skip, limit=limit)

@router.get("/{warehouse_id}", response_model=WarehouseResponse)
def read_warehouse(warehouse_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_warehouse = WarehouseService.get_warehouse(db, warehouse_id=warehouse_id)
    if db_warehouse is None:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return db_warehouse
