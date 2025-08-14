-- 1) Monthly revenue (completed orders only)
WITH completed AS (
  SELECT oi.*, o.order_datetime
  FROM order_items oi
  JOIN orders o ON o.order_id = oi.order_id
  WHERE o.status = 'completed'
)
SELECT strftime('%Y-%m', order_datetime) AS year_month,
       ROUND(SUM(line_total), 2) AS monthly_revenue
FROM completed
GROUP BY 1
ORDER BY 1;

-- 2) Top 10 products by revenue (completed orders)
WITH completed AS (
  SELECT oi.*, p.product_name, p.category, o.status
  FROM order_items oi
  JOIN orders o ON o.order_id = oi.order_id
  JOIN products p ON p.product_id = oi.product_id
  WHERE o.status = 'completed'
)
SELECT product_id, product_name, category,
       ROUND(SUM(line_total), 2) AS total_revenue
FROM completed
GROUP BY 1,2,3
ORDER BY total_revenue DESC
LIMIT 10;

-- 3) New vs Returning customers per month
WITH order_min AS (
  SELECT o.order_id, o.customer_id, date(o.order_datetime) AS od, strftime('%Y-%m', o.order_datetime) AS ym
  FROM orders o
  WHERE o.status = 'completed'
),
first_order AS (
  SELECT customer_id, MIN(od) AS first_od
  FROM order_min
  GROUP BY customer_id
)
SELECT om.ym AS year_month,
       SUM(CASE WHEN om.od = fo.first_od THEN 1 ELSE 0 END) AS new_customers,
       SUM(CASE WHEN om.od > fo.first_od THEN 1 ELSE 0 END) AS returning_orders
FROM order_min om
JOIN first_order fo ON fo.customer_id = om.customer_id
GROUP BY om.ym
ORDER BY om.ym;

-- 4) Average order value per month (completed)
WITH completed_orders AS (
  SELECT o.order_id, o.order_datetime,
         SUM(oi.line_total) AS order_value
  FROM orders o
  JOIN order_items oi ON oi.order_id = o.order_id
  WHERE o.status = 'completed'
  GROUP BY o.order_id, o.order_datetime
)
SELECT strftime('%Y-%m', order_datetime) AS year_month,
       ROUND(AVG(order_value), 2) AS avg_order_value
FROM completed_orders
GROUP BY 1
ORDER BY 1;

-- 5) Category performance (revenue & quantity) for completed orders
WITH completed AS (
  SELECT p.category, oi.quantity, oi.line_total, o.order_datetime
  FROM order_items oi
  JOIN orders o ON o.order_id = oi.order_id
  JOIN products p ON p.product_id = oi.product_id
  WHERE o.status = 'completed'
)
SELECT strftime('%Y-%m', order_datetime) AS year_month,
       category,
       SUM(quantity) AS total_qty,
       ROUND(SUM(line_total), 2) AS total_revenue
FROM completed
GROUP BY 1,2
ORDER BY 1,2;
