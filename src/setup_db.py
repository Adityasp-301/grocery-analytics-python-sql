
"""Create SQLite DB and load CSVs.
Usage: python src/setup_db.py
"""
import os, sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
SQL_DIR = os.path.join(BASE_DIR, "sql")
DB_PATH = os.path.join(BASE_DIR, "ecom.db")

def main():
    # Create (or reset) the DB
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Create schema
    with open(os.path.join(SQL_DIR, "schema.sql"), "r", encoding="utf-8") as f:
        cur.executescript(f.read())

    # Load data
    customers = pd.read_csv(os.path.join(DATA_DIR, "customers.csv"))
    products = pd.read_csv(os.path.join(DATA_DIR, "products.csv"))
    orders = pd.read_csv(os.path.join(DATA_DIR, "orders.csv"))
    order_items = pd.read_csv(os.path.join(DATA_DIR, "order_items.csv"))

    customers.to_sql("customers", conn, if_exists="append", index=False)
    products.to_sql("products", conn, if_exists="append", index=False)
    orders.to_sql("orders", conn, if_exists="append", index=False)
    order_items.to_sql("order_items", conn, if_exists="append", index=False)

    conn.commit()
    conn.close()
    print("Database created at:", DB_PATH)

if __name__ == "__main__":
    main()
