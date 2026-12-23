
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INTEGRATED_DIR = BASE_DIR / "data" / "integrated"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

orders_file = INTEGRATED_DIR / "unified_orders.csv"
customers_file = INTEGRATED_DIR / "unified_customers.csv"

orders = pd.read_csv(orders_file)
customers = pd.read_csv(customers_file)

results = []

# Check duplicate order IDs
duplicate_orders = orders["order_id"].duplicated().sum()

results.append({
    "validation": "Duplicate Order IDs",
    "failed_records": int(duplicate_orders),
    "status": "PASS" if duplicate_orders == 0 else "FAIL"
})

# Check duplicate customer IDs
duplicate_customers = customers["customer_id"].duplicated().sum()

results.append({
    "validation": "Duplicate Customer IDs",
    "failed_records": int(duplicate_customers),
    "status": "PASS" if duplicate_customers == 0 else "FAIL"
})

# Check orders with missing customer references
invalid_customers = orders[
    ~orders["customer_id"].isin(customers["customer_id"])
]

results.append({
    "validation": "Invalid Customer References",
    "failed_records": len(invalid_customers),
    "status": "PASS" if len(invalid_customers) == 0 else "FAIL"
})

# Check missing essential order values
missing_order_ids = orders["order_id"].isna().sum()
missing_products = orders["product_id"].isna().sum()

results.append({
    "validation": "Missing Order IDs",
    "failed_records": int(missing_order_ids),
    "status": "PASS" if missing_order_ids == 0 else "FAIL"
})

results.append({
    "validation": "Missing Product IDs",
    "failed_records": int(missing_products),
    "status": "PASS" if missing_products == 0 else "FAIL"
})

report = pd.DataFrame(results)

report.to_csv(
    REPORT_DIR / "integration_validation_report.csv",
    index=False
)

print("\nINTEGRATION VALIDATION REPORT")
print(report.to_string(index=False))

if (report["status"] == "PASS").all():
    print("\nAll integration validations passed.")
else:
    print("\nSome integration checks need attention.")
