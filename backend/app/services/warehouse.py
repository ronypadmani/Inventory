from sqlalchemy.orm import Session
from app.models.warehouse import Warehouse
from app.schemas.warehouse import WarehouseCreate

class WarehouseService:
    @staticmethod
    def get_warehouses(db: Session, skip: int = 0, limit: int = 100):
        return db.query(Warehouse).offset(skip).limit(limit).all()

    @staticmethod
    def get_warehouse(db: Session, warehouse_id: int):
        return db.query(Warehouse).filter(Warehouse.id == warehouse_id).first()

    @staticmethod
    def create_warehouse(db: Session, warehouse: WarehouseCreate):
        db_warehouse = Warehouse(**warehouse.dict())
        db.add(db_warehouse)
        db.commit()
        db.refresh(db_warehouse)
        return db_warehouse
