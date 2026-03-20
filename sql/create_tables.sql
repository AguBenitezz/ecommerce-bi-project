-- sql/create_tables.sql

-- Crear esquema opcional
CREATE SCHEMA IF NOT EXISTS ecommerce;
SET search_path TO ecommerce;

-- Tabla de clientes
CREATE TABLE IF NOT EXISTS customers (
    customer_id     SERIAL PRIMARY KEY,
    full_name       VARCHAR(150),
    city            VARCHAR(100),
    signup_date     DATE
);

-- Tabla de productos
CREATE TABLE IF NOT EXISTS products (
    product_id      SERIAL PRIMARY KEY,
    product_name    VARCHAR(150),
    category        VARCHAR(100),
    price           NUMERIC(10,2),
    stock           INT
);

-- Tabla de pedidos
CREATE TABLE IF NOT EXISTS orders (
    order_id        SERIAL PRIMARY KEY,
    customer_id     INT REFERENCES customers(customer_id),
    order_date      TIMESTAMP,
    payment_method  VARCHAR(50),
    total_amount    NUMERIC(10,2)
);

-- Detalle de pedidos
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id   SERIAL PRIMARY KEY,
    order_id        INT REFERENCES orders(order_id),
    product_id      INT REFERENCES products(product_id),
    quantity        INT,
    unit_price      NUMERIC(10,2)
);
