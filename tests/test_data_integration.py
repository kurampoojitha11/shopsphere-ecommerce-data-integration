
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

def test_unified_orders_file_exists():
    assert (DATA / "integrated" / "unified_orders.csv").exists()

def test_unified_customers_file_exists():
    assert (DATA / "integrated" / "unified_customers.csv").exists()

def test_unified_orders_have_unique_ids():
    df = pd.read_csv(DATA / "integrated" / "unified_orders.csv")
    assert df["order_id"].is_unique

def test_unified_customers_have_unique_ids():
    df = pd.read_csv(DATA / "integrated" / "unified_customers.csv")
    assert df["customer_id"].is_unique

def test_order_customer_references():
    orders = pd.read_csv(DATA / "integrated" / "unified_orders.csv")
    customers = pd.read_csv(DATA / "cleaned" / "customers_clean.csv")

    valid_customers = set(customers["customer_id"])
    assert set(orders["customer_id"]).issubset(valid_customers)

def test_order_product_references():
    orders = pd.read_csv(DATA / "integrated" / "unified_orders.csv")
    products = pd.read_csv(DATA / "cleaned" / "products_clean.csv")

    valid_products = set(products["product_id"])
    assert set(orders["product_id"]).issubset(valid_products)

def test_website_orders_are_integrated():
    df = pd.read_csv(DATA / "integrated" / "unified_orders.csv")
    assert len(df) == 10
    assert (df["source_system"] == "Website").all()

def test_mobile_source_is_not_misclassified():
    # The current mobile_orders.csv contains rejected-record data,
    # not valid mobile transactions.
    df = pd.read_csv(DATA / "integrated" / "unified_orders.csv")
    assert not df["order_id"].astype(str).str.startswith("M").any()
