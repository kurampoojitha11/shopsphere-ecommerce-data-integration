
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "reconciliation" / "output"

files = {
    "Order Payment": "order_payment_matching.csv",
    "Amount Mismatch": "amount_mismatch_report.csv",
    "Order Delivery": "order_delivery_matching.csv"
}

results = []

for report_name, filename in files.items():

    file_path = OUTPUT_DIR / filename

    if not file_path.exists():
        results.append({
            "report": report_name,
            "records": 0,
            "issues": "REPORT NOT FOUND",
            "status": "FAIL"
        })
        continue

    df = pd.read_csv(file_path)

    if "reconciliation_status" in df.columns:
        issues = df["reconciliation_status"].isin([
            "UNRESOLVED",
            "ORPHAN_PAYMENT",
            "ORPHAN_DELIVERY",
            "MISSING_PAYMENT",
            "MISSING_DELIVERY"
        ]).sum()

    elif "status" in df.columns:
        issues = df["status"].isin([
            "UNRESOLVED",
            "AMOUNT_MISMATCH"
        ]).sum()

    else:
        issues = 0

    results.append({
        "report": report_name,
        "records": len(df),
        "issues": int(issues),
        "status": "PASS" if issues == 0 else "CHECK"
    })

validation = pd.DataFrame(results)

validation.to_csv(
    OUTPUT_DIR / "reconciliation_validation.csv",
    index=False
)

print("\nRECONCILIATION VALIDATION")
print(validation.to_string(index=False))
