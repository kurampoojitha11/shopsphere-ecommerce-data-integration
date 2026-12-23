import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
CLEANED_DIR = os.path.join(BASE_DIR, "data", "cleaned")
REJECTED_DIR = os.path.join(BASE_DIR, "data", "rejected")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

summary = []
for folder, label in [(RAW_DIR, "raw"), (CLEANED_DIR, "cleaned")]:
    for file in sorted(os.listdir(folder)):
        if file.endswith(".csv") and os.path.getsize(os.path.join(folder, file)) > 0:
            df = pd.read_csv(os.path.join(folder, file))
            summary.append({
                "folder": label,
                "file_name": file,
                "rows": len(df),
                "columns": len(df.columns),
                "duplicate_rows": int(df.duplicated().sum()),
                "missing_values": int(df.isnull().sum().sum()),
                "status": "PASS" if df.duplicated().sum() == 0 else "CHECK"
            })

summary_df = pd.DataFrame(summary)
print(summary_df)

rejected_file = os.path.join(REJECTED_DIR, "rejected_records.csv")
rejected_count = 0
if os.path.exists(rejected_file) and os.path.getsize(rejected_file) > 0:
    rejected_count = len(pd.read_csv(rejected_file))
print("\nRejected records:", rejected_count)

with open(os.path.join(REPORTS_DIR, "data_quality_report.md"), "w") as f:
    f.write("# Data Quality Report\n\n")
    f.write(summary_df.to_markdown(index=False))
    f.write(f"\n\nRejected Records: {rejected_count}\n")

print("Report saved: reports/data_quality_report.md")