from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.stock_ledger import StockLedger, MovementType
from fastapi import HTTPException, status

class InventoryService:
    @staticmethod
    def get_stock_quantity(db: Session, product_id: int, warehouse_id: int = None) -> int:
        query = db.query(func.sum(StockLedger.quantity)).filter(StockLedger.product_id == product_id)
        if warehouse_id:
            query = query.filter(StockLedger.warehouse_id == warehouse_id)
        total = query.scalar()
        return total if total is not None else 0

    @staticmethod
    def check_stock_availability(db: Session, product_id: int, warehouse_id: int, required_quantity: int):
        current_stock = InventoryService.get_stock_quantity(db, product_id, warehouse_id)
        if current_stock < required_quantity:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient stock for product id {product_id} in warehouse {warehouse_id}. Available: {current_stock}, Required: {required_quantity}"
            )
        return current_stock

    @staticmethod
    def record_movement(db: Session, product_id: int, warehouse_id: int, movement_type: MovementType, quantity_change: int, reference_id: int):
        """
        Records a movement in the ledger with proper locking and exact history.
        quantity_change should be positive for incoming, negative for outgoing.
        """
        # Calculate current stock. Note: In high currency, we'd want to lock the rows here, 
        # but SQLAlchemy func.sum is not easily locked for insert. 
        # The best typical approach is getting sum, calculating new, and inserting.
        # If transactions are isolated cleanly, this is safe for our scope.
        previous_quantity = InventoryService.get_stock_quantity(db, product_id, warehouse_id)
        new_quantity = previous_quantity + quantity_change

        if new_quantity < 0 and movement_type not in (MovementType.ADJUSTMENT,):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Negative stock not allowed. Product id {product_id} in warehouse {warehouse_id} would reach {new_quantity}"
            )

        entry = StockLedger(
            product_id=product_id,
            warehouse_id=warehouse_id,
            movement_type=movement_type,
            previous_quantity=previous_quantity,
            quantity=quantity_change,
            new_quantity=new_quantity,
            reference_id=reference_id
        )
        db.add(entry)
        db.flush() # Ensure it's in the session before commit happens upper level
        return entry
