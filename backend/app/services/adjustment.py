from sqlalchemy.orm import Session
from app.models.adjustment import Adjustment
from app.models.stock_ledger import MovementType
from app.schemas.adjustment import AdjustmentCreate
from app.services.inventory_service import InventoryService

class AdjustmentService:
    @staticmethod
    def get_adjustments(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Adjustment).offset(skip).limit(limit).all()

    @staticmethod
    def create_adjustment(db: Session, adjustment: AdjustmentCreate):
        # Record the adjustment
        db_adjustment = Adjustment(**adjustment.dict())
        db.add(db_adjustment)
        db.flush()

        # Update the ledger directly since adjustments take immediate effect
        InventoryService.record_movement(
            db=db,
            product_id=adjustment.product_id,
            warehouse_id=adjustment.warehouse_id,
            movement_type=MovementType.ADJUSTMENT,
            quantity_change=adjustment.quantity, # Can be negative or positive depending on shortage/excess
            reference_id=db_adjustment.id
        )

        db.commit()
        db.refresh(db_adjustment)
        return db_adjustment
