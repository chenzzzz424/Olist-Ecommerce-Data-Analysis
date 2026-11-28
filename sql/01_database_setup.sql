
-- ==========================================
-- 01_database_setup.sql
-- Olist 电商数据分析项目：数据库初始化
-- ==========================================

-- 创建数据库
CREATE DATABASE IF NOT EXISTS ecommerce
DEFAULT CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- 选择数据库
USE ecommerce;

-- 查看当前数据库
SELECT DATABASE();

-- 查看数据库中的数据表
SHOW TABLES;
