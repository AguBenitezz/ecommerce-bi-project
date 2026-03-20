-- sql/create_views.sql
SET search_path TO ecommerce;

-- Ventas mensuales
CREATE OR REPLACE VIEW v_ventas_mensuales AS
SELECT
    DATE_TRUNC('month', o.order_date)::date AS mes,
    SUM(o.total_amount) AS ventas_totales,
    COUNT(DISTINCT o.order_id) AS cantidad_pedidos
FROM orders o
GROUP BY 1
ORDER BY 1;

-- Ventas por categoría de producto
CREATE OR REPLACE VIEW v_ventas_por_categoria AS
SELECT
    p.category,
    SUM(oi.quantity * oi.unit_price) AS ventas_categoria,
    COUNT(DISTINCT oi.product_id) AS cant_productos,
    COUNT(DISTINCT oi.order_id) AS cant_pedidos
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY ventas_categoria DESC;

-- Top 20 productos
CREATE OR REPLACE VIEW v_top_productos AS
SELECT
    p.product_id,
    p.product_name,
    p.category,
    SUM(oi.quantity) AS unidades_vendidas,
    SUM(oi.quantity * oi.unit_price) AS ventas_producto
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY ventas_producto DESC
LIMIT 20;

-- Clientes: nuevos vs recurrentes y LTV básico
CREATE OR REPLACE VIEW v_clientes_resumen AS
SELECT
    c.customer_id,
    c.full_name,
    c.city,
    MIN(o.order_date)::date AS primera_compra,
    COUNT(DISTINCT o.order_id) AS cantidad_pedidos,
    SUM(o.total_amount) AS total_gastado,
    CASE
        WHEN COUNT(DISTINCT o.order_id) = 1 THEN 'Nuevo'
        ELSE 'Recurrente'
    END AS tipo_cliente
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.full_name, c.city
ORDER BY total_gastado DESC;
