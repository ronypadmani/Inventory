from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.adjustment import AdjustmentCreate, AdjustmentResponse
from app.services.adjustment import AdjustmentService
from app.auth.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/adjustments", tags=["adjustments"])

@router.post("/", response_model=AdjustmentResponse, status_code=status.HTTP_201_CREATED)
def create_adjustment(adjustment: AdjustmentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return AdjustmentService.create_adjustment(db=db, adjustment=adjustment)

@router.get("/", response_model=List[AdjustmentResponse])
def read_adjustments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return AdjustmentService.get_adjustments(db, skip=skip, limit=limit)
