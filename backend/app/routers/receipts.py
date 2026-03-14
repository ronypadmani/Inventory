from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.receipt import ReceiptCreate, ReceiptResponse
from app.services.receipt import ReceiptService
from app.auth.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/receipts", tags=["receipts"])

@router.post("/", response_model=ReceiptResponse, status_code=status.HTTP_201_CREATED)
def create_receipt(receipt: ReceiptCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ReceiptService.create_receipt(db=db, receipt=receipt)

@router.get("/", response_model=List[ReceiptResponse])
def read_receipts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return ReceiptService.get_receipts(db, skip=skip, limit=limit)

@router.post("/{receipt_id}/validate", response_model=ReceiptResponse)
def validate_receipt(receipt_id: int, warehouse_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Validates a receipt and adds stock to the designated warehouse."""
    return ReceiptService.validate_receipt(db=db, receipt_id=receipt_id, warehouse_id=warehouse_id)
