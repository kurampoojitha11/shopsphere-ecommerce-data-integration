import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEANED_DIR = os.path.join(BASE_DIR, "data", "cleaned")

customers = pd.read_csv(os.path.join(CLEANED_DIR, "customers_clean.csv"))
products = pd.read_csv(os.path.join(CLEANED_DIR, "products_clean.csv"))
orders = pd.read_csv(os.path.join(CLEANED_DIR, "orders_clean.csv"))
items = pd.read_csv(os.path.join(CLEANED_DIR, "order_items_clean.csv"))
payments = pd.read_csv(os.path.join(CLEANED_DIR, "payments_clean.csv"))
deliveries = pd.read_csv(os.path.join(CLEANED_DIR, "deliveries_clean.csv"))

for name, df in [("customers", customers), ("products", products),
                 ("orders", orders), ("order_items", items),
                 ("payments", payments), ("deliveries", deliveries)]:
    print(f"{name}: {df.shape}, duplicates={df.duplicated().sum()}, missing={int(df.isnull().sum().sum())}")

print("\nDuplicate customer_id:", customers["customer_id"].duplicated().sum())
print("Duplicate product_id:", products["product_id"].duplicated().sum())
print("Duplicate order_id:", orders["order_id"].duplicated().sum())
print("Duplicate payment_id:", payments["payment_id"].duplicated().sum())
print("Duplicate delivery_id:", deliveries["delivery_id"].duplicated().sum())

print("\nInvalid customer_id in orders:", orders[~orders["customer_id"].isin(customers["customer_id"])]["order_id"].tolist())
print("Invalid product_id in orders:", orders[~orders["product_id"].isin(products["product_id"])]["order_id"].tolist())
print("Invalid order_id in payments:", payments[~payments["order_id"].isin(orders["order_id"])]["order_id"].tolist())
print("Invalid order_id in deliveries:", deliveries[~deliveries["order_id"].isin(orders["order_id"])]["order_id"].tolist())

print("\nOrders without payment:", orders[~orders["order_id"].isin(payments["order_id"])]["order_id"].tolist())
print("Orders without delivery:", orders[~orders["order_id"].isin(deliveries["order_id"])]["order_id"].tolist())

orders["calculated_amount"] = orders["quantity"] * orders["unit_price"]
print("Total amount mismatches:", (orders["calculated_amount"] != orders["total_amount"]).sum())
print("\nValidation completed")