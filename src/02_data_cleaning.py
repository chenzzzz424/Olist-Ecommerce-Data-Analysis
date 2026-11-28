import pandas as pd
import numpy as np
import os
import glob
from pathlib import Path

# 获取数据文件夹路径
data_path = r"C:\Users\cbh05\PycharmProjects\pythonProject5\Ecommerce_Analytics\data\raw"

# 获取所有CSV文件
csv_files = glob.glob(os.path.join(data_path, "*.csv"))



# 获取项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[1]#自动获取项目的根目录

# 原始数据文件夹
RAW_PATH = PROJECT_ROOT / "data" / "raw"

# 清洗后数据文件夹
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed"

# 如果文件夹不存在，则创建
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

# 需要处理的七张核心数据表
files = [
    "olist_customers_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "olist_geolocation_dataset.csv"
]

# 每张表需要转换的日期字段
date_columns = {
    "olist_orders_dataset.csv": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    "olist_order_items_dataset.csv": [
        "shipping_limit_date"
    ]
}

# 4.记录数据质量报告
quality_reports = []

# 遍历七张数据表
for file in files:

    print("\n正在处理：", file)

    # 读取原始数据
    df = pd.read_csv(RAW_PATH / file, low_memory=False)

    # 记录原始数据规模
    original_rows = len(df)

    # 检查缺失值
    missing = df.isnull().sum()

    # 检查完全重复的行
    duplicate_count = df.duplicated().sum()

    # 删除完全重复的行
    df = df.drop_duplicates()

    # 日期字段转换
    for col in date_columns.get(file, []):
        df[col] = pd.to_datetime(
            df[col],
            errors="coerce"
        )
    #确认日期转换是否成功
    # 查看日期字段的数据类型
    for col in date_columns.get(file, []):
        print(col, df[col].dtype)
    #统计清洗后的缺失值
    missing_after=df.isnull().sum()

    # 保存数据质量报告
    for col in df.columns:
        quality_reports.append({
            "file": file,
            "column": col,
            "missing_count": int(missing[col]),
            "missing_rate": round(
                missing[col] / original_rows * 100, 2
            ) if original_rows else 0
        })

    # 输出处理结果
    print("原始行数：", original_rows)
    print("重复行数：", duplicate_count)
    print("处理后行数：", len(df))

    print("清洗后缺失值：")
    print(missing_after)

    # 保存清洗后的数据
    output_path = PROCESSED_PATH / file

    df.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("保存成功：", output_path)

# 输出数据质量报告
report = pd.DataFrame(quality_reports)

report.to_csv(
    PROCESSED_PATH / "data_quality_report.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n所有数据处理完成！")
#没有对缺失值进行统一填充
#订单配送日期缺失可能是代表订单尚未完成




