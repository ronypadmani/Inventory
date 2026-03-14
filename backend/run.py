import uvicorn
import sys

if __name__ == "__main__":
    print("Starting Inventory System Backend...")
    try:
        # Runs the FastAPI app automatically
        uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)
