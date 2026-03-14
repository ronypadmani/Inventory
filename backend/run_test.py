import requests

API_URL = "http://localhost:8000"

def test_inventory():
    print("Testing Inventory Synchronization and Ledger History...")

    # Log in
    login_data = {"username": "admin@ims.com", "password": "admin123"}
    resp = requests.post(f"{API_URL}/auth/login", data=login_data)
    token = resp.json().get("access_token")
    headers = {"Authorization": f"Bearer {token}"}

    # Create a receipt
    receipt_data = {
        "items": [
            {"product_id": 1, "quantity": 100}
        ]
    }
    r = requests.post(f"{API_URL}/receipts/", json=receipt_data, headers=headers)
    receipt_id = r.json()["id"]

    # Validate receipt against warehouse 1
    requests.post(f"{API_URL}/receipts/{receipt_id}/validate?warehouse_id=1", headers=headers)
    print("Receipt of 100 Laptop items validated for Warehouse 1.")

    # Create delivery
    delivery_data = {
        "items": [
            {"product_id": 1, "quantity": 20}
        ]
    }
    d = requests.post(f"{API_URL}/deliveries/", json=delivery_data, headers=headers)
    delivery_id = d.json()["id"]

    # Validate delivery from warehouse 1
    requests.post(f"{API_URL}/deliveries/{delivery_id}/validate?warehouse_id=1", headers=headers)
    print("Delivery of 20 Laptop items validated from Warehouse 1.")

    # Create transfer
    transfer_data = {
        "source_warehouse_id": 1,
        "dest_warehouse_id": 2,
        "product_id": 1,
        "quantity": 30
    }
    t = requests.post(f"{API_URL}/transfers/", json=transfer_data, headers=headers)
    transfer_id = t.json()["id"]

    # Validate Transfer
    requests.post(f"{API_URL}/transfers/{transfer_id}/validate", headers=headers)
    print("Transfer of 30 Laptop items from WH1 to WH2 validated.")

    # Get Dashboard
    dash = requests.get(f"{API_URL}/dashboard/", headers=headers).json()
    print("\n--- Dashboard Metrics ---")
    print(f"Total Incoming Stock: {dash['total_incoming_stock']}")
    print(f"Total Outgoing Stock: {dash['total_outgoing_stock']}")
    
    print("\n--- Recent Activity Log ---")
    for log in dash["recent_activity"]:
        print(f"Operation: {log['movement_type']}, Qty Change: {log['quantity_change']}")

if __name__ == "__main__":
    try:
        test_inventory()
    except Exception as e:
        print(f"Error connecting to backend or running test: {e}")
