from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from app.models.delivery import Delivery, DeliveryItem, DeliveryStatus
from app.models.stock_ledger import MovementType
from app.schemas.delivery import DeliveryCreate
from app.services.inventory_service import InventoryService

class DeliveryService:
    @staticmethod
    def get_deliveries(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Delivery).offset(skip).limit(limit).all()

    @staticmethod
    def create_delivery(db: Session, delivery: DeliveryCreate):
        db_delivery = Delivery(status=DeliveryStatus.PENDING)
        db.add(db_delivery)
        db.flush()

        for item in delivery.items:
            db_item = DeliveryItem(
                delivery_id=db_delivery.id,
                product_id=item.product_id,
                quantity=item.quantity
            )
            db.add(db_item)
        
        db.commit()
        db.refresh(db_delivery)
        return db_delivery

    @staticmethod
    def validate_delivery(db: Session, delivery_id: int, warehouse_id: int):
        """Validates delivery, checks stock, and deducts from warehouse."""
        db_delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
        if not db_delivery:
            raise HTTPException(status_code=404, detail="Delivery not found")
        
        if db_delivery.status != DeliveryStatus.PENDING:
            raise HTTPException(status_code=400, detail="Delivery is not in PENDING state")

        # First check availability for all items
        for item in db_delivery.items:
            InventoryService.check_stock_availability(
                db=db,
                product_id=item.product_id,
                warehouse_id=warehouse_id,
                required_quantity=item.quantity
            )

        # Then deduct stock
        for item in db_delivery.items:
            InventoryService.record_movement(
                db=db,
                product_id=item.product_id,
                warehouse_id=warehouse_id,
                movement_type=MovementType.DELIVERY,
                quantity_change=-item.quantity, # Negative quantity for delivery
                reference_id=db_delivery.id
            )
        
        db_delivery.status = DeliveryStatus.VALIDATED
        db_delivery.validated_at = datetime.utcnow()
        db.commit()
        db.refresh(db_delivery)
        return db_delivery
