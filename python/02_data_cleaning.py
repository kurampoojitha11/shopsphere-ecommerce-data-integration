import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
INTEGRATED_DIR = os.path.join(BASE_DIR, "data", "integrated")
CLEANED_DIR = os.path.join(BASE_DIR, "data", "cleaned")
REJECTED_DIR = os.path.join(BASE_DIR, "data", "rejected")
os.makedirs(CLEANED_DIR, exist_ok=True)
os.makedirs(REJECTED_DIR, exist_ok=True)

# Customers clean
customers = pd.read_csv(os.path.join(INTEGRATED_DIR, "unified_customers.csv"), dtype={"mobile_number": str})
customers = customers.drop_duplicates(subset=["customer_id"])
customers.to_csv(os.path.join(CLEANED_DIR, "customers_clean.csv"), index=False)
print("customers_clean:", customers.shape)

# Products clean already created by 03_product_mapping.py
products = pd.read_csv(os.path.join(CLEANED_DIR, "products_clean.csv"))
print("products_clean:", products.shape)

# Orders clean
orders = pd.read_csv(os.path.join(INTEGRATED_DIR, "unified_orders.csv"))
orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce").dt.date
orders = orders.drop_duplicates(subset=["order_id"])
orders = orders.dropna(subset=["order_id", "customer_id", "product_id"])
orders.to_csv(os.path.join(CLEANED_DIR, "orders_clean.csv"), index=False)
print("orders_clean:", orders.shape)

# Payments clean
payments = pd.read_csv(os.path.join(RAW_DIR, "payments.csv"))
payments = payments.rename(columns={"order_reference": "order_id"})
payments["payment_date"] = pd.to_datetime(payments["payment_date"], format="mixed", dayfirst=True, errors="coerce").dt.date
payments["payment_status"] = payments["payment_status"].astype(str).str.strip().str.title()

# Orphan payment W9999 rejected loki
rejected = payments[~payments["order_id"].isin(orders["order_id"])].copy()
rejected["reason"] = "Orphan payment - order not found"
rejected.to_csv(os.path.join(REJECTED_DIR, "rejected_records.csv"), index=False)
print("rejected_records:", rejected.shape)

payments = payments[payments["order_id"].isin(orders["order_id"])]
payments.to_csv(os.path.join(CLEANED_DIR, "payments_clean.csv"), index=False)
print("payments_clean:", payments.shape)

# Deliveries clean
deliveries = pd.read_csv(os.path.join(RAW_DIR, "deliveries.csv"))
deliveries = deliveries.rename(columns={"order_reference": "order_id"})
deliveries["dispatch_date"] = pd.to_datetime(deliveries["dispatch_date"], format="mixed", dayfirst=True, errors="coerce").dt.date
deliveries["delivery_date"] = pd.to_datetime(deliveries["delivery_date"], format="mixed", dayfirst=True, errors="coerce").dt.date
deliveries["delivery_status"] = deliveries["delivery_status"].astype(str).str.strip().str.title()
deliveries = deliveries[deliveries["order_id"].isin(orders["order_id"])]
deliveries.to_csv(os.path.join(CLEANED_DIR, "deliveries_clean.csv"), index=False)
print("deliveries_clean:", deliveries.shape)

print("Cleaning completed")