import requests
import time
import random

API_URL = "http://localhost:8000"

def run_tests():
    report = []
    
    def log(msg, success=True):
        status = "[PASS]" if success else "[FAIL]"
        print(f"{status} {msg}")
        report.append(f"{status} {msg}")

    print("--- Starting IMS API Verification ---")

    # 1. Authentication
    # Register a random user
    email = f"testuser_{random.randint(1000, 9999)}@ims.com"
    pwd = "password123"
    
    resp = requests.post(f"{API_URL}/auth/register", json={"email": email, "password": pwd})
    if resp.status_code == 201:
        log("Auth: Registration successful")
    else:
        log(f"Auth: Registration failed: {resp.text}", False)

    # Login
    resp = requests.post(f"{API_URL}/auth/login", data={"username": email, "password": pwd})
    if resp.status_code == 200:
        token = resp.json().get("access_token")
        headers = {"Authorization": f"Bearer {token}"}
        log("Auth: Login successful and JWT retrieved")
    else:
        log(f"Auth: Login failed: {resp.text}", False)
        return report

    # Profile
    resp = requests.get(f"{API_URL}/auth/profile", headers=headers)
    if resp.status_code == 200 and resp.json().get("email") == email:
        log("Auth: Profile fetched correctly")
    else:
        log("Auth: Profile fetch failed", False)

    # 2. Products
    sku_num = random.randint(10000, 99999)
    prod_data = {
        "name": f"Test Product {sku_num}",
        "sku": f"SKU-{sku_num}",
        "category": "Test",
        "unit_of_measure": "pcs"
    }
    resp = requests.post(f"{API_URL}/products/", json=prod_data, headers=headers)
    if resp.status_code == 201:
        prod_id = resp.json().get("id")
        log("Products: Create product successful")
    else:
        log(f"Products: Create product failed: {resp.text}", False)
        return report

    resp = requests.get(f"{API_URL}/products/{prod_id}", headers=headers)
    if resp.status_code == 200:
        log("Products: Fetch single product successful")
    else:
        log("Products: Fetch single product failed", False)

    resp = requests.get(f"{API_URL}/products/?sku={sku_num}", headers=headers)
    if resp.status_code == 200 and len(resp.json()) > 0:
        log("Products: Search/Filter by SKU successful")
    else:
        log("Products: Search/Filter failed", False)

    # Note: We won't delete the product as we need it for stock tests
    
    # 3. Warehouses
    wh_data = {
        "name": f"Test Warehouse {random.randint(100, 999)}",
        "location": "Test Location"
    }
    resp = requests.post(f"{API_URL}/warehouses/", json=wh_data, headers=headers)
    if resp.status_code == 201:
        wh_id = resp.json().get("id")
        log("Warehouses: Create warehouse successful")
    else:
        log("Warehouses: Create warehouse failed", False)
        return report

    # 4. Receipts & Stock Ledger Updates
    receipt_qty = 100
    r_data = {"items": [{"product_id": prod_id, "quantity": receipt_qty}]}
    resp = requests.post(f"{API_URL}/receipts/", json=r_data, headers=headers)
    receipt_id = resp.json().get("id")
    log("Receipts: Created pending receipt")

    resp = requests.post(f"{API_URL}/receipts/{receipt_id}/validate?warehouse_id={wh_id}", headers=headers)
    if resp.status_code == 200:
        log(f"Receipts: Validated receipt for {receipt_qty} items")
    else:
        log("Receipts: Validation failed", False)

    # 5. Deliveries
    delivery_qty = 30
    d_data = {"items": [{"product_id": prod_id, "quantity": delivery_qty}]}
    resp = requests.post(f"{API_URL}/deliveries/", json=d_data, headers=headers)
    delivery_id = resp.json().get("id")

    resp = requests.post(f"{API_URL}/deliveries/{delivery_id}/validate?warehouse_id={wh_id}", headers=headers)
    if resp.status_code == 200:
        log(f"Deliveries: Validated delivery of {delivery_qty} items")
    else:
        log("Deliveries: Validation failed", False)

    # Deliveries: Negative Stock Prevention
    d_fail_data = {"items": [{"product_id": prod_id, "quantity": 1000}]} # We only have 70 left
    f_resp = requests.post(f"{API_URL}/deliveries/", json=d_fail_data, headers=headers)
    f_id = f_resp.json().get("id")
    v_resp = requests.post(f"{API_URL}/deliveries/{f_id}/validate?warehouse_id={wh_id}", headers=headers)
    if v_resp.status_code == 400:
        log("Deliveries: Successfully prevented negative stock delivery")
    else:
        log("Deliveries: FAILED to prevent negative stock", False)

    # 6. Transfers
    # Need second warehouse
    wh2_resp = requests.post(f"{API_URL}/warehouses/", json={"name": "WH2"}, headers=headers)
    wh2_id = wh2_resp.json().get("id")

    transfer_qty = 20
    t_data = {
        "source_warehouse_id": wh_id,
        "dest_warehouse_id": wh2_id,
        "product_id": prod_id,
        "quantity": transfer_qty
    }
    resp = requests.post(f"{API_URL}/transfers/", json=t_data, headers=headers)
    transfer_id = resp.json().get("id")

    v_resp = requests.post(f"{API_URL}/transfers/{transfer_id}/validate", headers=headers)
    if v_resp.status_code == 200:
        log(f"Transfers: Successfully validated transfer of {transfer_qty} items")
    else:
        log("Transfers: Validation failed", False)

    # Let's verify Negative transfers as well
    t2_data = t_data.copy()
    t2_data["quantity"] = 1000
    t2_resp = requests.post(f"{API_URL}/transfers/", json=t2_data, headers=headers)
    t2_id = t2_resp.json().get("id")
    v2_resp = requests.post(f"{API_URL}/transfers/{t2_id}/validate", headers=headers)
    if v2_resp.status_code == 400:
        log("Transfers: Successfully prevented invalid negative stock transfer")
    else:
        log("Transfers: FAILED to prevent negative transfer", False)

    # 7. Adjustments
    aj_resp = requests.post(f"{API_URL}/adjustments/", json={
        "warehouse_id": wh_id,
        "product_id": prod_id,
        "quantity": 5 # Finding 5 extra
    }, headers=headers)
    if aj_resp.status_code == 201:
        log("Adjustments: Successfully applied stock adjustment")
    else:
        log("Adjustments: Failed to apply adjustment", False)

    # 8. Dashboard Analytics & Ledger Check
    dash_resp = requests.get(f"{API_URL}/dashboard/", headers=headers)
    if dash_resp.status_code == 200:
        dash = dash_resp.json()
        log("Dashboard: Successfully retrieved metrics")
        
        # We expect at least the product we created and the receipt/delivery totals to be > 0.
        inc = dash.get("total_incoming_stock")
        out = dash.get("total_outgoing_stock")
        if inc >= receipt_qty and out >= delivery_qty:
            log(f"Dashboard Data: Totals look consistent (Inc: {inc}, Out: {out})")
        else:
            log("Dashboard Data: Consistency error in incoming/outgoing totals", False)
            
        # Check Ledger Activity format
        activity = dash.get("recent_activity", [])
        if len(activity) > 0:
            sample = activity[0]
            if "movement_type" in sample and "quantity_change" in sample:
                log("Stock Ledger: Ledger entries are returning correctly formulated")
            else:
                log("Stock Ledger: Ledger response format invalid", False)
        else:
             log("Stock Ledger: No recent activity found", False)
             
    else:
        log("Dashboard: Failed to retrieve metrics", False)

    print("\n--- Test Run Complete ---")
    return report

if __name__ == "__main__":
    report = run_tests()
    
    with open("verification_report.txt", "w") as f:
        f.write("System Verification Report\n==========================\n\n")
        f.write("\n".join(report))
        f.write("\n\nAll endpoint checks complete.")
    print("Report saved to verification_report.txt")
