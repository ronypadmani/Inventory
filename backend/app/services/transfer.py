from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from app.models.transfer import Transfer, TransferStatus
from app.models.stock_ledger import MovementType
from app.schemas.transfer import TransferCreate
from app.services.inventory_service import InventoryService

class TransferService:
    @staticmethod
    def get_transfers(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Transfer).offset(skip).limit(limit).all()

    @staticmethod
    def create_transfer(db: Session, transfer: TransferCreate):
        if transfer.source_warehouse_id == transfer.dest_warehouse_id:
            raise HTTPException(status_code=400, detail="Source and destination warehouses must be different")

        db_transfer = Transfer(
            source_warehouse_id=transfer.source_warehouse_id,
            dest_warehouse_id=transfer.dest_warehouse_id,
            product_id=transfer.product_id,
            quantity=transfer.quantity,
            status=TransferStatus.PENDING
        )
        db.add(db_transfer)
        db.commit()
        db.refresh(db_transfer)
        return db_transfer

    @staticmethod
    def validate_transfer(db: Session, transfer_id: int):
        db_transfer = db.query(Transfer).filter(Transfer.id == transfer_id).first()
        if not db_transfer:
            raise HTTPException(status_code=404, detail="Transfer not found")
        
        if db_transfer.status != TransferStatus.PENDING:
            raise HTTPException(status_code=400, detail="Transfer is not in PENDING state")

        # Check availability in source warehouse
        InventoryService.check_stock_availability(
            db=db,
            product_id=db_transfer.product_id,
            warehouse_id=db_transfer.source_warehouse_id,
            required_quantity=db_transfer.quantity
        )

        # Deduct from source warehouse
        InventoryService.record_movement(
            db=db,
            product_id=db_transfer.product_id,
            warehouse_id=db_transfer.source_warehouse_id,
            movement_type=MovementType.TRANSFER_OUT,
            quantity_change=-db_transfer.quantity,
            reference_id=db_transfer.id
        )

        # Add to destination warehouse
        InventoryService.record_movement(
            db=db,
            product_id=db_transfer.product_id,
            warehouse_id=db_transfer.dest_warehouse_id,
            movement_type=MovementType.TRANSFER_IN,
            quantity_change=db_transfer.quantity,
            reference_id=db_transfer.id
        )
        
        db_transfer.status = TransferStatus.VALIDATED
        db_transfer.validated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_transfer)
        return db_transfer
