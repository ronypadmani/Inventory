from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from app.models.receipt import Receipt, ReceiptItem, ReceiptStatus
from app.models.stock_ledger import MovementType
from app.schemas.receipt import ReceiptCreate
from app.services.inventory_service import InventoryService

class ReceiptService:
    @staticmethod
    def get_receipts(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Receipt).offset(skip).limit(limit).all()

    @staticmethod
    def create_receipt(db: Session, receipt: ReceiptCreate):
        db_receipt = Receipt(status=ReceiptStatus.PENDING)
        db.add(db_receipt)
        db.flush()

        for item in receipt.items:
            db_item = ReceiptItem(
                receipt_id=db_receipt.id,
                product_id=item.product_id,
                quantity=item.quantity
            )
            db.add(db_item)
        
        db.commit()
        db.refresh(db_receipt)
        return db_receipt

    @staticmethod
    def validate_receipt(db: Session, receipt_id: int, warehouse_id: int):
        """Validates receipt and adds incoming stock to the specified warehouse."""
        db_receipt = db.query(Receipt).filter(Receipt.id == receipt_id).first()
        if not db_receipt:
            raise HTTPException(status_code=404, detail="Receipt not found")
        
        if db_receipt.status != ReceiptStatus.PENDING:
            raise HTTPException(status_code=400, detail="Receipt is not in PENDING state")

        for item in db_receipt.items:
            # Positive quantity for receipt
            InventoryService.record_movement(
                db=db,
                product_id=item.product_id,
                warehouse_id=warehouse_id,
                movement_type=MovementType.RECEIPT,
                quantity_change=item.quantity,
                reference_id=db_receipt.id
            )
        
        db_receipt.status = ReceiptStatus.VALIDATED
        db_receipt.validated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_receipt)
        return db_receipt
