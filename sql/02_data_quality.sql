
-- ==========================================
-- 02_data_quality.sql
-- Olist 电商数据分析项目：数据质量检查
-- ==========================================

USE ecommerce;


-- ==========================================
-- 1. 检查七张表的数据量
-- ==========================================

SELECT 'customers' AS table_name, COUNT(*) AS total_rows
FROM customers

UNION ALL

SELECT 'orders', COUNT(*) FROM orders

UNION ALL

SELECT 'order_items', COUNT(*) FROM order_items

UNION ALL

SELECT 'payments', COUNT(*) FROM payments

UNION ALL

SELECT 'products', COUNT(*) FROM products

UNION ALL

SELECT 'sellers', COUNT(*) FROM sellers

UNION ALL

SELECT 'geolocation', COUNT(*) FROM geolocation;


-- ==========================================
-- 2. 检查主键重复情况
-- ==========================================

-- customers
SELECT customer_id, COUNT(*) AS duplicate_count
FROM customers
GROUP BY customer_id
HAVING COUNT(*) > 1;


-- orders
SELECT order_id, COUNT(*) AS duplicate_count
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1;


-- order_items
SELECT order_id, order_item_id, COUNT(*) AS duplicate_count
FROM order_items
GROUP BY order_id, order_item_id
HAVING COUNT(*) > 1;


-- payments
SELECT order_id, payment_sequential, COUNT(*) AS duplicate_count
FROM payments
GROUP BY order_id, payment_sequential
HAVING COUNT(*) > 1;


-- products
SELECT product_id, COUNT(*) AS duplicate_count
FROM products
GROUP BY product_id
HAVING COUNT(*) > 1;


-- sellers
SELECT seller_id, COUNT(*) AS duplicate_count
FROM sellers
GROUP BY seller_id
HAVING COUNT(*) > 1;


-- ==========================================
-- 3. 检查 customers 缺失值
-- ==========================================

SELECT
    SUM(customer_id IS NULL) AS null_customer_id,
    SUM(customer_unique_id IS NULL) AS null_customer_unique_id,
    SUM(customer_city IS NULL) AS null_customer_city,
    SUM(customer_state IS NULL) AS null_customer_state
FROM customers;


-- ==========================================
-- 4. 检查 orders 缺失值
-- ==========================================

SELECT
    SUM(order_id IS NULL) AS null_order_id,
    SUM(customer_id IS NULL) AS null_customer_id,
    SUM(order_status IS NULL) AS null_order_status,
    SUM(order_purchase_timestamp IS NULL) AS null_purchase_time,
    SUM(order_delivered_customer_date IS NULL) AS null_delivery_time,
    SUM(order_estimated_delivery_date IS NULL) AS null_estimated_time
FROM orders;


-- ==========================================
-- 5. 检查 order_items 缺失值
-- ==========================================

SELECT
    SUM(order_id IS NULL) AS null_order_id,
    SUM(product_id IS NULL) AS null_product_id,
    SUM(seller_id IS NULL) AS null_seller_id,
    SUM(price IS NULL) AS null_price
FROM order_items;


-- ==========================================
-- 6. 检查 payments 缺失值
-- ==========================================

SELECT
    SUM(order_id IS NULL) AS null_order_id,
    SUM(payment_type IS NULL) AS null_payment_type,
    SUM(payment_value IS NULL) AS null_payment_value
FROM payments;


-- ==========================================
-- 7. 检查 products 缺失值
-- ==========================================

SELECT
    SUM(product_id IS NULL) AS null_product_id,
    SUM(product_category_name IS NULL) AS null_category,
    SUM(product_weight_g IS NULL) AS null_weight,
    SUM(product_length_cm IS NULL) AS null_length,
    SUM(product_height_cm IS NULL) AS null_height,
    SUM(product_width_cm IS NULL) AS null_width
FROM products;


-- ==========================================
-- 8. 检查 sellers 缺失值
-- ==========================================

SELECT
    SUM(seller_id IS NULL) AS null_seller_id,
    SUM(seller_city IS NULL) AS null_seller_city,
    SUM(seller_state IS NULL) AS null_seller_state
FROM sellers;


-- ==========================================
-- 9. 检查 geolocation 缺失值
-- ==========================================

SELECT
    SUM(geolocation_zip_code_prefix IS NULL) AS null_zip,
    SUM(geolocation_lat IS NULL) AS null_lat,
    SUM(geolocation_lng IS NULL) AS null_lng
FROM geolocation;
