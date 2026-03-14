# Inventory Management System (IMS)

A Core Inventory Management System built using FastAPI, PostgreSQL, and React.

## Features
- JWT Authentication
- Dashboard Metrics
- Product & Warehouse Management
- Core Stock Ledger for tracking all operations
- Receipts (Incoming Stock)
- Deliveries (Outgoing Stock)
- Internal Transfers (Warehouse A to Warehouse B)
- Adjustments (Physical count corrections)

## System Requirements
- Docker and Docker Compose (recommended)
- Python 3.10+ and Node.js 18+ (if running manually)

## Quick Start (Docker)
1. Clone or navigate to the project root directory.
2. Run `docker-compose up -d --build`
3. The backend will be available at `http://localhost:8000`. Swagger API docs are at `http://localhost:8000/docs`.
4. The database is seeded automatically with an admin user:
   - Email: `admin@ims.com`
   - Password: `admin123`
5. Products and Warehouses are also pre-seeded.

*Frontend via Docker is not configured. To run the frontend, run it manually.*

## Running Manually

### Backend
1. `cd backend`
2. Create virtual environment: `python -m venv venv` and activate it.
3. Install dependencies: `pip install -r requirements.txt`
4. Setup PostgreSQL and configure `.env` (check `backend/.env` for default setup).
5. Run dev server: `uvicorn app.main:app --reload`
6. Seed database (optional): `python seed.py`

### Frontend
1. `cd frontend`
2. Install dependencies: `npm install`
3. Run dev server: `npm run dev`
4. Open your browser at the local Vite port (usually `http://localhost:5173`). Have the backend running on port `8000`.
