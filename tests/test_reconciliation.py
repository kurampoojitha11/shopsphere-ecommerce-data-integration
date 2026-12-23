
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "reconciliation" / "output"

def test_payment_matching_report_exists():
    assert (OUTPUT / "order_payment_matching.csv").exists()

def test_amount_mismatch_report_exists():
    assert (OUTPUT / "amount_mismatch_report.csv").exists()

def test_delivery_matching_report_exists():
    assert (OUTPUT / "order_delivery_matching.csv").exists()

def test_reconciliation_summary_exists():
    assert (OUTPUT / "reconciliation_summary.csv").exists()

def test_payment_report_has_order_references():
    df = pd.read_csv(OUTPUT / "order_payment_matching.csv")
    assert "order_reference" in df.columns

def test_delivery_report_has_order_references():
    df = pd.read_csv(OUTPUT / "order_delivery_matching.csv")
    assert "order_reference" in df.columns

def test_mobile_orders_are_flagged_unresolved():
    df = pd.read_csv(OUTPUT / "order_payment_matching.csv")

    mobile_rows = df[
        df["order_reference"].astype(str).str.startswith("M")
    ]

    if not mobile_rows.empty:
        assert mobile_rows["match_status"].astype(str).str.contains(
            "UNRESOLVED"
        ).all()

def test_missing_delivery_is_identified():
    df = pd.read_csv(OUTPUT / "order_delivery_matching.csv")

    missing = df[
        df["order_reference"] == "W1006"
    ]

    assert not missing.empty
