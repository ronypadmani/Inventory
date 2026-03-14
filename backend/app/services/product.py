from sqlalchemy.orm import Session
from app.models.product import Product
from app.schemas.product import ProductCreate

class ProductService:
    @staticmethod
    def get_products(db: Session, skip: int = 0, limit: int = 100, sku: str = None, category: str = None):
        query = db.query(Product)
        if sku:
            query = query.filter(Product.sku.ilike(f"%{sku}%"))
        if category:
            query = query.filter(Product.category.ilike(f"%{category}%"))
        return query.offset(skip).limit(limit).all()

    @staticmethod
    def get_product(db: Session, product_id: int):
        return db.query(Product).filter(Product.id == product_id).first()

    @staticmethod
    def create_product(db: Session, product: ProductCreate):
        db_product = Product(**product.dict())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def update_product(db: Session, product_id: int, product_update: ProductCreate):
        db_product = ProductService.get_product(db, product_id)
        if db_product:
            for key, value in product_update.dict().items():
                setattr(db_product, key, value)
            db.commit()
            db.refresh(db_product)
        return db_product

    @staticmethod
    def delete_product(db: Session, product_id: int):
        db_product = ProductService.get_product(db, product_id)
        if db_product:
            db.delete(db_product)
            db.commit()
        return db_product
