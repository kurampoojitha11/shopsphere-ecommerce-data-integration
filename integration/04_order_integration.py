
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "integrated"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

website_file = RAW_DIR / "website_orders.csv"
mobile_file = RAW_DIR / "mobile_orders.csv"

website = pd.read_csv(website_file)

# Standardize website orders
website = website.rename(columns={
    "website_order_id": "order_id"
})

website["order_date"] = pd.to_datetime(
    website["order_date"],
    dayfirst=True,
    errors="coerce"
).dt.strftime("%Y-%m-%d")

website["source_system"] = "Website"

website = website[[
    "order_id",
    "customer_id",
    "product_id",
    "order_date",
    "quantity",
    "unit_price",
    "order_status",
    "source_system"
]]

# Remove duplicate website order IDs
website = website.drop_duplicates(
    subset=["order_id"],
    keep="first"
)

orders = [website]

# Check mobile source structure
required_mobile_columns = [
    "mobile_order_id",
    "customer_mobile",
    "item_code",
    "purchase_date",
    "item_quantity",
    "selling_price",
    "status"
]

if mobile_file.exists():
    mobile = pd.read_csv(mobile_file)

    if all(col in mobile.columns for col in required_mobile_columns):
        print("Mobile order structure is valid.")

        # Do not guess customer or product mappings.
        print(
            "Mobile integration requires approved customer "
            "and product mappings before combining."
        )

    else:
        print("WARNING: Mobile source structure is incorrect.")
        print("Mobile orders skipped. No fake records created.")

# Combine available orders
unified_orders = pd.concat(
    orders,
    ignore_index=True
)

unified_orders.to_csv(
    OUTPUT_DIR / "unified_orders.csv",
    index=False
)

print("\nOrder integration completed.")
print("Website orders:", len(website))
print("Integrated orders:", len(unified_orders))
print("Mobile orders: Not integrated")
