from sqlalchemy.orm import Session
from app.database import engine, SessionLocal, Base
from app.models.user import User
from app.models.warehouse import Warehouse
from app.models.product import Product
from app.models.stock_ledger import StockLedger # import to drop
from app.models.receipt import Receipt
from app.models.delivery import Delivery
from app.models.transfer import Transfer
from app.models.adjustment import Adjustment
from app.auth.utils import get_password_hash

def seed_db():
    Base.metadata.drop_all(bind=engine) # Drop all
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Check if we already seeded
    if db.query(User).count() > 0:
        print("Database already seeded.")
        return

    # User
    admin = User(email="admin@ims.com", password_hash=get_password_hash("admin123"))
    db.add(admin)

    # Warehouses
    wh1 = Warehouse(name="Main Warehouse", location="New York")
    wh2 = Warehouse(name="Secondary Warehouse", location="Los Angeles")
    db.add(wh1)
    db.add(wh2)

    # Products
    p1 = Product(name="Laptop", sku="TECH-LAPTOP-01", category="Electronics", unit_of_measure="pcs", description="High-end laptop")
    p2 = Product(name="Mouse", sku="TECH-MOUSE-01", category="Electronics", unit_of_measure="pcs", description="Wireless mouse")
    p3 = Product(name="Desk", sku="FURN-DESK-01", category="Furniture", unit_of_measure="pcs", description="Office desk")
    
    db.add(p1)
    db.add(p2)
    db.add(p3)

    db.commit()
    print("Database seeded with initial user (admin@ims.com/admin123), warehouses, and products.")
    db.close()

if __name__ == "__main__":
    seed_db()
