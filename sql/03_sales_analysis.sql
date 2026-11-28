
-- ==========================================
-- 03_sales_analysis.sql
-- Olist 电商数据分析项目：销售业务分析
-- ==========================================

USE ecommerce;


-- ==========================================
-- 1. 订单状态分析
-- 分析不同订单状态的数量
-- ==========================================

SELECT
    order_status,
    COUNT(*) AS order_count
FROM orders
GROUP BY order_status
ORDER BY order_count DESC;


-- ==========================================
-- 2. 核心销售指标分析
-- 总订单量、总支付金额、平均客单价
-- ==========================================

SELECT
    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(p.payment_value), 2) AS total_payment,

    ROUND(
        SUM(p.payment_value) /
        COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value

FROM orders o

JOIN payments p
ON o.order_id = p.order_id;


-- ==========================================
-- 3. 月度销售趋势分析
-- ==========================================

SELECT

    DATE_FORMAT(
        o.order_purchase_timestamp,
        '%Y-%m'
    ) AS sales_month,

    COUNT(DISTINCT o.order_id) AS order_count,

    ROUND(
        SUM(p.payment_value), 2
    ) AS total_sales

FROM orders o

JOIN payments p
ON o.order_id = p.order_id

GROUP BY sales_month

ORDER BY sales_month;


-- ==========================================
-- 4. 商品类别销售分析
-- ==========================================

SELECT

    COALESCE(
        p.product_category_name,
        'unknown'
    ) AS product_category,

    COUNT(*) AS sales_quantity,

    COUNT(DISTINCT oi.order_id) AS order_count,

    ROUND(SUM(oi.price), 2) AS total_sales

FROM order_items oi

LEFT JOIN products p
ON oi.product_id = p.product_id

GROUP BY product_category

ORDER BY total_sales DESC

LIMIT 10;


-- ==========================================
-- 5. TOP 10 热销商品分析
-- ==========================================

SELECT

    oi.product_id,

    p.product_category_name,

    COUNT(*) AS sales_quantity,

    COUNT(DISTINCT oi.order_id) AS order_count,

    ROUND(SUM(oi.price), 2) AS total_sales

FROM order_items oi

LEFT JOIN products p
ON oi.product_id = p.product_id

GROUP BY
    oi.product_id,
    p.product_category_name

ORDER BY sales_quantity DESC

LIMIT 10;


-- ==========================================
-- 6. TOP 10 商家销售表现分析
-- ==========================================

SELECT

    s.seller_id,

    s.seller_city,

    COUNT(DISTINCT oi.order_id) AS order_count,

    COUNT(*) AS sales_quantity,

    ROUND(SUM(oi.price), 2) AS total_sales

FROM sellers s

JOIN order_items oi
ON s.seller_id = oi.seller_id

GROUP BY
    s.seller_id,
    s.seller_city

ORDER BY total_sales DESC

LIMIT 10;
