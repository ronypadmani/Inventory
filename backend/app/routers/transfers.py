from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.transfer import TransferCreate, TransferResponse
from app.services.transfer import TransferService
from app.auth.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/transfers", tags=["transfers"])

@router.post("/", response_model=TransferResponse, status_code=status.HTTP_201_CREATED)
def create_transfer(transfer: TransferCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return TransferService.create_transfer(db=db, transfer=transfer)

@router.get("/", response_model=List[TransferResponse])
def read_transfers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return TransferService.get_transfers(db, skip=skip, limit=limit)

@router.post("/{transfer_id}/validate", response_model=TransferResponse)
def validate_transfer(transfer_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Validates a transfer, moving stock between warehouses."""
    return TransferService.validate_transfer(db=db, transfer_id=transfer_id)
