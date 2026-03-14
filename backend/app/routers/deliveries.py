from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.delivery import DeliveryCreate, DeliveryResponse
from app.services.delivery import DeliveryService
from app.auth.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/deliveries", tags=["deliveries"])

@router.post("/", response_model=DeliveryResponse, status_code=status.HTTP_201_CREATED)
def create_delivery(delivery: DeliveryCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return DeliveryService.create_delivery(db=db, delivery=delivery)

@router.get("/", response_model=List[DeliveryResponse])
def read_deliveries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return DeliveryService.get_deliveries(db, skip=skip, limit=limit)

@router.post("/{delivery_id}/validate", response_model=DeliveryResponse)
def validate_delivery(delivery_id: int, warehouse_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Validates a delivery and removes stock from the designated warehouse."""
    return DeliveryService.validate_delivery(db=db, delivery_id=delivery_id, warehouse_id=warehouse_id)
