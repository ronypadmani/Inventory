from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base

# Import routers
from app.routers import auth, products, warehouses, receipts, deliveries, transfers, adjustments, dashboard

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventory Management System API",
    description="Core IMS Backend",
    version="1.0.0"
)

# CORS config
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Since it's local test, allowing all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(products.router)
app.include_router(warehouses.router)
app.include_router(receipts.router)
app.include_router(deliveries.router)
app.include_router(transfers.router)
app.include_router(adjustments.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Inventory Management System API"}
