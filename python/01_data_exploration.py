import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
INTEGRATED_DIR = os.path.join(BASE_DIR, "data", "integrated")

files = [
    os.path.join(RAW_DIR, "website_orders.csv"),
    os.path.join(RAW_DIR, "mobile_orders.csv"),
    os.path.join(RAW_DIR, "customers.csv"),
    os.path.join(RAW_DIR, "products.csv"),
    os.path.join(RAW_DIR, "payments.csv"),
    os.path.join(RAW_DIR, "deliveries.csv"),
    os.path.join(INTEGRATED_DIR, "unified_orders.csv"),
    os.path.join(INTEGRATED_DIR, "unified_customers.csv"),
]

for file in files:
    print("\n" + "=" * 70)
    print(os.path.basename(file))
    if not os.path.exists(file):
        print("File not found")
        continue
    df = pd.read_csv(file)
    print("Shape:", df.shape)
    print("\nColumns:", list(df.columns))
    print("\nData Types:\n", df.dtypes)
    print("\nMissing Values:\n", df.isnull().sum())
    print("\nDuplicate Rows:", df.duplicated().sum())
    print("\nFirst 5 Rows:\n", df.head())