# src/02_load_to_postgres.py

import psycopg2
from psycopg2 import sql
from pathlib import Path
import csv
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

load_dotenv(BASE_DIR / ".env")

conn = psycopg2.connect(
    host=os.getenv("PG_HOST"),
    port=os.getenv("PG_PORT"),
    dbname=os.getenv("PG_DB"),
    user=os.getenv("PG_USER"),
    password=os.getenv("PG_PASSWORD"),
)

conn.autocommit = True
cur = conn.cursor()

def truncate_tables():
    cur.execute("SET search_path TO ecommerce;")
    cur.execute("TRUNCATE TABLE order_items RESTART IDENTITY CASCADE;")
    cur.execute("TRUNCATE TABLE orders RESTART IDENTITY CASCADE;")
    cur.execute("TRUNCATE TABLE products RESTART IDENTITY CASCADE;")
    cur.execute("TRUNCATE TABLE customers RESTART IDENTITY CASCADE;")
    print("Tablas truncadas.")

def load_csv(table_name, columns, filename):
    path = RAW_DIR / filename
    print(f"Cargando {filename} en {table_name}...")

    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        cols_sql = sql.SQL(", ").join(map(sql.Identifier, columns))
        placeholders = sql.SQL(", ").join(sql.Placeholder() * len(columns))

        insert_stmt = sql.SQL("""
            INSERT INTO ecommerce.{table} ({cols})
            VALUES ({values})
        """).format(
            table=sql.Identifier(table_name),
            cols=cols_sql,
            values=placeholders
        )

        for row in reader:
            values = [row[col] for col in columns]
            cur.execute(insert_stmt, values)

    print(f"OK: {filename}")

if __name__ == "__main__":
    try:
        truncate_tables()

        load_csv(
            "customers",
            ["customer_id", "full_name", "city", "signup_date"],
            "customers.csv"
        )
        load_csv(
            "products",
            ["product_id", "product_name", "category", "price", "stock"],
            "products.csv"
        )
        load_csv(
            "orders",
            ["order_id", "customer_id", "order_date", "payment_method", "total_amount"],
            "orders.csv"
        )
        load_csv(
            "order_items",
            ["order_item_id", "order_id", "product_id", "quantity", "unit_price"],
            "order_items.csv"
        )

    finally:
        cur.close()
        conn.close()
        print("Conexión cerrada.")
