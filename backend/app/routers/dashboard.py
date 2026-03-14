from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.schemas.dashboard import DashboardMetrics
from app.auth.dependencies import get_current_user
from app.models.user import User
from app.models.product import Product
from app.models.receipt import Receipt, ReceiptStatus
from app.models.delivery import Delivery, DeliveryStatus
from app.models.transfer import Transfer, TransferStatus
from app.models.stock_ledger import StockLedger, MovementType
from app.models.warehouse import Warehouse

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

LOW_STOCK_THRESHOLD = 5

@router.get("/", response_model=DashboardMetrics)
def get_dashboard_metrics(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    total_products = db.query(Product).count()
    
    pending_receipts = db.query(Receipt).filter(Receipt.status == ReceiptStatus.PENDING).count()
    pending_deliveries = db.query(Delivery).filter(Delivery.status == DeliveryStatus.PENDING).count()
    scheduled_transfers = db.query(Transfer).filter(Transfer.status == TransferStatus.PENDING).count()

    # Get stock grouped by product
    stock_group = db.query(
        StockLedger.product_id,
        func.sum(StockLedger.quantity).label('total_quantity')
    ).group_by(StockLedger.product_id).all()

    low_stock = 0
    out_of_stock = 0
    products_with_stock = set()

    for item in stock_group:
        products_with_stock.add(item.product_id)
        if item.total_quantity <= 0:
            out_of_stock += 1
        elif item.total_quantity <= LOW_STOCK_THRESHOLD:
            low_stock += 1

    # Products with zero entries in ledger are also out of stock
    missing_stock_products = total_products - len(products_with_stock)
    out_of_stock += missing_stock_products

    # Calculate Incoming and Outgoing Totals
    incoming_total = db.query(func.sum(StockLedger.quantity)).filter(
        StockLedger.movement_type.in_([MovementType.RECEIPT, MovementType.TRANSFER_IN]),
        StockLedger.quantity > 0
    ).scalar() or 0

    outgoing_total = db.query(func.sum(StockLedger.quantity)).filter(
        StockLedger.movement_type.in_([MovementType.DELIVERY, MovementType.TRANSFER_OUT]),
        StockLedger.quantity < 0
    ).scalar() or 0

    # Get Recent Activity (last 10 entries)
    recent_entries = db.query(
        StockLedger.id,
        Product.name.label("product_name"),
        Warehouse.name.label("warehouse_name"),
        StockLedger.movement_type,
        StockLedger.quantity.label("quantity_change"),
        StockLedger.created_at
    ).join(Product, Product.id == StockLedger.product_id)\
     .join(Warehouse, Warehouse.id == StockLedger.warehouse_id)\
     .order_by(StockLedger.created_at.desc())\
     .limit(10).all()

    return DashboardMetrics(
        total_products=total_products,
        total_incoming_stock=abs(incoming_total),
        total_outgoing_stock=abs(outgoing_total),
        low_stock_items=low_stock,
        out_of_stock_items=out_of_stock,
        pending_receipts=pending_receipts,
        pending_deliveries=pending_deliveries,
        scheduled_transfers=scheduled_transfers,
        recent_activity=recent_entries
    )
