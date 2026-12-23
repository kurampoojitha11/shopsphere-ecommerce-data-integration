
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cleaned"

def test_customers_file_exists():
    assert (DATA / "customers_clean.csv").exists()

def test_products_file_exists():
    assert (DATA / "products_clean.csv").exists()

def test_orders_file_exists():
    assert (DATA / "orders_clean.csv").exists()

def test_customers_have_no_duplicate_ids():
    df = pd.read_csv(DATA / "customers_clean.csv")
    assert df["customer_id"].is_unique

def test_products_have_no_duplicate_ids():
    df = pd.read_csv(DATA / "products_clean.csv")
    assert df["product_id"].is_unique

def test_orders_have_no_duplicate_ids():
    df = pd.read_csv(DATA / "orders_clean.csv")
    assert df["order_id"].is_unique

def test_order_items_have_valid_quantity():
    df = pd.read_csv(DATA / "order_items_clean.csv")
    assert (df["quantity"] > 0).all()

def test_order_items_have_valid_prices():
    df = pd.read_csv(DATA / "order_items_clean.csv")
    assert (df["unit_price"] >= 0).all()

def test_line_total_calculation():
    df = pd.read_csv(DATA / "order_items_clean.csv")
    expected = df["quantity"] * df["unit_price"]
    assert (df["line_total"] == expected).all()
