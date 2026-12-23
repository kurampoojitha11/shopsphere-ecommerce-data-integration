
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "customers.csv"
OUTPUT_DIR = BASE_DIR / "data" / "integrated"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_FILE)

# Standardize text fields
for col in ["customer_name", "email", "city"]:
    df[col] = df[col].astype("string").str.strip()

df["email"] = df["email"].str.lower()
df["mobile_number"] = (
    df["mobile_number"].astype("string").str.strip()
)

# Remove duplicate customer IDs
before = len(df)

df = df.drop_duplicates(
    subset=["customer_id"],
    keep="first"
)

removed = before - len(df)

# Save unified customer dataset
df.to_csv(
    OUTPUT_DIR / "unified_customers.csv",
    index=False
)

print("Customer mapping completed.")
print("Original records:", before)
print("Duplicates removed:", removed)
print("Final customers:", len(df))
