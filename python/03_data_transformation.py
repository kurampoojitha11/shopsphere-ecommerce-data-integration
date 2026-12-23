import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEANED_DIR = os.path.join(BASE_DIR, "data", "cleaned")

orders = pd.read_csv(os.path.join(CLEANED_DIR, "orders_clean.csv"))
orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
orders["order_year"] = orders["order_date"].dt.year
orders["order_month"] = orders["order_date"].dt.month
orders["order_date"] = orders["order_date"].dt.date
orders.to_csv(os.path.join(CLEANED_DIR, "orders_clean.csv"), index=False)

items = orders[["order_id", "product_id", "quantity", "unit_price", "total_amount"]].drop_duplicates()
items.to_csv(os.path.join(CLEANED_DIR, "order_items_clean.csv"), index=False)
print("order_items_clean:", items.shape)
print(items.head())