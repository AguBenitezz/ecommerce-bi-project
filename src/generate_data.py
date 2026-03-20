import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random
from pathlib import Path

# --------- Configuración ---------
BASE_DIR = Path(__file__).resolve().parent.parent  # carpeta ecommerce_bi
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

fake = Faker("es_AR")

N_CUSTOMERS = 500
N_PRODUCTS = 200
N_ORDERS = 3000

START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

CATEGORIES = [
    "Electrónica",
    "Ropa",
    "Hogar",
    "Deportes",
    "Juguetes",
    "Belleza",
]

PAYMENT_METHODS = ["Tarjeta crédito", "Tarjeta débito", "Transferencia", "Efectivo"]

# --------- Clientes ---------
customers = []
for cid in range(1, N_CUSTOMERS + 1):
    customers.append({
        "customer_id": cid,
        "full_name": fake.name(),
        "city": fake.city(),
        "signup_date": fake.date_between(start_date="-3y", end_date="today")
    })

df_customers = pd.DataFrame(customers)

# --------- Productos ---------
products = []
for pid in range(1, N_PRODUCTS + 1):
    category = random.choice(CATEGORIES)
    price = round(random.uniform(5, 500), 2)
    stock = random.randint(10, 500)
    products.append({
        "product_id": pid,
        "product_name": f"Producto {pid}",
        "category": category,
        "price": price,
        "stock": stock
    })

df_products = pd.DataFrame(products)

# --------- Pedidos y Detalle ---------
def random_date(start, end):  # Devuelve una fecha aleatoria entre un rango, con hora incluida.
    delta = end - start
    random_days = random.randrange(delta.days)
    random_seconds = random.randrange(24 * 60 * 60)
    return start + timedelta(days=random_days, seconds=random_seconds)

orders = []
order_items = []

order_id = 1
order_item_id = 1

# Bucle para generar 3000 pedidos
for oid in range(1, N_ORDERS + 1):
    customer_id = random.randint(1, N_CUSTOMERS)
    order_date = random_date(START_DATE, END_DATE)
    payment_method = random.choice(PAYMENT_METHODS)

    # Cantidad de ítems por pedido
    num_items = random.randint(1, 5)
    chosen_products = random.sample(range(1, N_PRODUCTS + 1), num_items)

    items_total = 0
    for pid in chosen_products:
        quantity = random.randint(1, 4)

        price = float(
            df_products.loc[df_products["product_id"] == pid, "price"].iloc[0]
        )
        items_total += price * quantity

        order_items.append({
            "order_item_id": order_item_id,
            "order_id": oid,
            "product_id": pid,
            "quantity": quantity,
            "unit_price": price
        })
        order_item_id += 1

    orders.append({
        "order_id": oid,
        "customer_id": customer_id,
        "order_date": order_date,
        "payment_method": payment_method,
        "total_amount": round(items_total, 2)
    })

df_orders = pd.DataFrame(orders)
df_order_items = pd.DataFrame(order_items)

# --------- Guardar CSV ---------
df_customers.to_csv(RAW_DIR / "customers.csv", index=False)
df_products.to_csv(RAW_DIR / "products.csv", index=False)
df_orders.to_csv(RAW_DIR / "orders.csv", index=False)
df_order_items.to_csv(RAW_DIR / "order_items.csv", index=False)

print("CSV generados en:", RAW_DIR)
