from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.stock_ledger import StockLedger, MovementType
from fastapi import HTTPException, status

class StockService:
    @staticmethod
    def add_ledger_entry(db: Session, product_id: int, warehouse_id: int, movement_type: MovementType, quantity: int, reference_id: int):
        entry = StockLedger(
            product_id=product_id,
            warehouse_id=warehouse_id,
            movement_type=movement_type,
            quantity=quantity,
            reference_id=reference_id
        )
        db.add(entry)
        db.flush() # Flush to get the ID if needed, but not necessary yet
        return entry

    @staticmethod
    def get_stock_quantity(db: Session, product_id: int, warehouse_id: int = None) -> int:
        query = db.query(func.sum(StockLedger.quantity)).filter(StockLedger.product_id == product_id)
        if warehouse_id:
            query = query.filter(StockLedger.warehouse_id == warehouse_id)
        
        total = query.scalar()
        return total if total is not None else 0

    @staticmethod
    def check_stock_availability(db: Session, product_id: int, warehouse_id: int, required_quantity: int):
        current_stock = StockService.get_stock_quantity(db, product_id, warehouse_id)
        if current_stock < required_quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock for product id {product_id} in warehouse {warehouse_id}. Available: {current_stock}, Required: {required_quantity}"
            )
        return True
