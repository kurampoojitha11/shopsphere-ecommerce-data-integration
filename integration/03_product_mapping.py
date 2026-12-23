
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "products.csv"
OUTPUT_DIR = BASE_DIR / "data" / "integrated"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_FILE)

# Standardize product information
for col in ["product_name", "category", "brand"]:
    df[col] = df[col].astype("string").str.strip()

df["product_id"] = df["product_id"].astype("string").str.strip()

df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

df["stock_quantity"] = pd.to_numeric(
    df["stock_quantity"], errors="coerce"
)

# Remove duplicate product IDs
before = len(df)

df = df.drop_duplicates(
    subset=["product_id"],
    keep="first"
)

print("Duplicate products removed:", before - len(df))

# Save cleaned product master
df.to_csv(
    BASE_DIR / "data" / "cleaned" / "products_clean.csv",
    index=False
)

# Create a mapping template for mobile product codes
mapping = pd.DataFrame(columns=[
    "item_code",
    "product_id",
    "mapping_status"
])

mapping.to_csv(
    OUTPUT_DIR / "product_mapping.csv",
    index=False
)

print("Product mapping preparation completed.")
print("Products available:", len(df))
print("Mobile item mappings require confirmation.")
