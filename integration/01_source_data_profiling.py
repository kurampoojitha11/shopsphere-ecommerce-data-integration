
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

files = [
    "website_orders.csv",
    "mobile_orders.csv",
    "customers.csv",
    "products.csv",
    "payments.csv",
    "deliveries.csv"
]

expected_columns = {
    "website_orders.csv": [
        "website_order_id", "customer_id", "product_id",
        "order_date", "quantity", "unit_price", "order_status"
    ],
    "mobile_orders.csv": [
        "mobile_order_id", "customer_mobile", "item_code",
        "purchase_date", "item_quantity", "selling_price", "status"
    ],
    "customers.csv": [
        "customer_id", "customer_name", "email",
        "mobile_number", "city", "registration_date"
    ],
    "products.csv": [
        "product_id", "product_name", "category",
        "brand", "unit_price", "stock_quantity"
    ],
    "payments.csv": [
        "payment_id", "order_reference", "payment_date",
        "payment_method", "payment_amount", "payment_status"
    ],
    "deliveries.csv": [
        "delivery_id", "order_reference", "courier_partner",
        "dispatch_date", "delivery_date", "delivery_status"
    ]
}

results = []

for filename in files:
    file_path = RAW_DIR / filename

    if not file_path.exists():
        print(f"FILE NOT FOUND: {filename}")
        continue

    df = pd.read_csv(file_path)

    actual_columns = list(df.columns)
    missing_columns = [
        col for col in expected_columns[filename]
        if col not in actual_columns
    ]

    results.append({
        "file_name": filename,
        "rows": len(df),
        "columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_values": int(df.isnull().sum().sum()),
        "schema_status": "PASS" if not missing_columns else "CHECK",
        "missing_columns": ", ".join(missing_columns)
    })

    print("\nDataset:", filename)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Duplicates:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum().sum())
    print("Missing expected columns:", missing_columns)

report = pd.DataFrame(results)

report.to_csv(
    REPORT_DIR / "source_data_profiling_output.csv",
    index=False
)

print("\nSource data profiling completed.")
print(report)
