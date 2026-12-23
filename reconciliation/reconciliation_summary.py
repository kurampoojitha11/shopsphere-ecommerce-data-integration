
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "reconciliation" / "output"

payment_file = OUTPUT_DIR / "order_payment_matching.csv"
amount_file = OUTPUT_DIR / "amount_mismatch_report.csv"
delivery_file = OUTPUT_DIR / "order_delivery_matching.csv"

payments = pd.read_csv(payment_file)
amounts = pd.read_csv(amount_file)
deliveries = pd.read_csv(delivery_file)

summary = {
    "metric": [
        "Total payment records checked",
        "Matched payments",
        "Orphan payments",
        "Unresolved mobile payments",
        "Orders without payments",
        "Amount mismatches",
        "Amount checks unresolved",
        "Total delivery records checked",
        "Matched deliveries",
        "Orphan deliveries",
        "Unresolved mobile deliveries",
        "Orders without delivery records"
    ],
    "count": [
        len(payments),
        (payments["reconciliation_status"] == "MATCHED").sum(),
        (payments["reconciliation_status"] == "ORPHAN_PAYMENT").sum(),
        (payments["reconciliation_status"] == "UNRESOLVED").sum(),
        (payments["reconciliation_status"] == "MISSING_PAYMENT").sum(),
        (amounts["status"] == "AMOUNT_MISMATCH").sum(),
        (amounts["status"] == "UNRESOLVED").sum(),
        len(deliveries),
        (deliveries["reconciliation_status"] == "MATCHED").sum(),
        (deliveries["reconciliation_status"] == "ORPHAN_DELIVERY").sum(),
        (deliveries["reconciliation_status"] == "UNRESOLVED").sum(),
        (deliveries["reconciliation_status"] == "MISSING_DELIVERY").sum()
    ]
}

report = pd.DataFrame(summary)

report.to_csv(
    OUTPUT_DIR / "reconciliation_summary.csv",
    index=False
)

print("\nSHOPSPHERE RECONCILIATION SUMMARY")
print("=" * 45)
print(report.to_string(index=False))
print("=" * 45)
print("Reconciliation summary generated successfully.")
