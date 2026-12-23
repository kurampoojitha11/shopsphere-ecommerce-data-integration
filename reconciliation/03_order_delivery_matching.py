
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_DIR = BASE_DIR / "reconciliation" / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(DATA_DIR / "orders_clean.csv")
deliveries = pd.read_csv(DATA_DIR / "deliveries_clean.csv")

order_ids = set(orders["order_id"].dropna())
delivery_refs = set(deliveries["order_reference"].dropna())

results = []

for _, delivery in deliveries.iterrows():

    order_ref = delivery["order_reference"]

    if order_ref in order_ids:
        status = "MATCHED"
        reason = "Delivery reference found in orders"
    elif str(order_ref).startswith("M"):
        status = "UNRESOLVED"
        reason = "Mobile order source data unavailable"
    else:
        status = "ORPHAN_DELIVERY"
        reason = "Delivery reference not found in orders"

    results.append({
        "delivery_id": delivery["delivery_id"],
        "order_reference": order_ref,
        "delivery_status": delivery["delivery_status"],
        "courier_partner": delivery["courier_partner"],
        "delivery_date": delivery["delivery_date"],
        "reconciliation_status": status,
        "reason": reason
    })

# Identify orders without delivery records
for order_id in order_ids - delivery_refs:

    results.append({
        "delivery_id": "",
        "order_reference": order_id,
        "delivery_status": "",
        "courier_partner": "",
        "delivery_date": "",
        "reconciliation_status": "MISSING_DELIVERY",
        "reason": "No delivery record found for order"
    })

report = pd.DataFrame(results)

report.to_csv(
    OUTPUT_DIR / "order_delivery_matching.csv",
    index=False
)

print("Order-delivery matching completed.")
print(report.to_string(index=False))
