
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_DIR = BASE_DIR / "reconciliation" / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(DATA_DIR / "orders_clean.csv")
payments = pd.read_csv(DATA_DIR / "payments_clean.csv")

order_ids = set(orders["order_id"].dropna())

results = []

for _, payment in payments.iterrows():
    order_ref = payment["order_reference"]

    if order_ref in order_ids:
        status = "MATCHED"
        reason = "Payment reference found in orders"
    elif str(order_ref).startswith("M"):
        status = "UNRESOLVED"
        reason = "Mobile order source data unavailable"
    else:
        status = "ORPHAN_PAYMENT"
        reason = "Payment reference not found in orders"

    results.append({
        "payment_id": payment["payment_id"],
        "order_reference": order_ref,
        "payment_amount": payment["payment_amount"],
        "payment_status": payment["payment_status"],
        "reconciliation_status": status,
        "reason": reason
    })

# Identify orders without any payment record
payment_refs = set(payments["order_reference"].dropna())

for order_id in order_ids - payment_refs:
    results.append({
        "payment_id": "",
        "order_reference": order_id,
        "payment_amount": "",
        "payment_status": "",
        "reconciliation_status": "MISSING_PAYMENT",
        "reason": "Order has no payment record"
    })

report = pd.DataFrame(results)

report.to_csv(
    OUTPUT_DIR / "order_payment_matching.csv",
    index=False
)

print("Order-payment matching completed.")
print(report.to_string(index=False))
