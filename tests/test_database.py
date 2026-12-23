
import mysql.connector

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "YOUR_MYSQL_PASSWORD",
    "database": "shopsphere"
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def test_database_connection():
    connection = get_connection()
    assert connection.is_connected()
    connection.close()

def test_required_tables_exist():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SHOW TABLES")
    tables = {row[0] for row in cursor.fetchall()}

    required_tables = {
        "customers",
        "products",
        "orders",
        "order_items",
        "payments",
        "deliveries"
    }

    assert required_tables.issubset(tables)

    cursor.close()
    connection.close()

def test_customers_table_has_records():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM customers")
    count = cursor.fetchone()[0]

    assert count > 0

    cursor.close()
    connection.close()

def test_orders_table_has_records():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM orders")
    count = cursor.fetchone()[0]

    assert count > 0

    cursor.close()
    connection.close()

def test_orders_have_valid_customer_references():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM orders o
        LEFT JOIN customers c
        ON o.customer_id = c.customer_id
        WHERE c.customer_id IS NULL
    """)

    invalid_count = cursor.fetchone()[0]
    assert invalid_count == 0

    cursor.close()
    connection.close()
