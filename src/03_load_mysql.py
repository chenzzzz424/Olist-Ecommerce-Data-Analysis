import pandas as pd
import os


from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# 获取项目根目录
PROJECT_ROOT=Path(__file__).resolve().parents[1] #自动定位项目根目录
# 加载环境变量
load_dotenv(PROJECT_ROOT / ".env")

# 数据库连接配置
db_url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

#创建数据库引擎
engine = create_engine(
    db_url,
    pool_pre_ping=True
)

#清晰后数据
data_path = PROJECT_ROOT / "data" / "processed"

#文件与数据库表名对应关系
tables = {
    "olist_customers_dataset.csv": "customers",
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "payments",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "olist_geolocation_dataset.csv": "geolocation"
}

#数据库连接测试
with engine.connect() as conn:
    print("连接成功")
#逐张导入数据库

try:
    for file, table_name in tables.items():
        print("\n正在导入：", table_name)

        # 读取清洗后的CSV 改成分批读取
        # df=pd.read_csv(
        #     data_path / file,
        #     low_memory=False
        # )
        chunks = pd.read_csv(
            data_path / file,
            chunksize=50000,
            low_memory=False
        )
        first_chunk=True#当前是否处理第一批数据 第一批需要创建数据表 而第二批进来不可以在创建数据表
        total_rows =0 #统计导入多少数据

        for chunk in chunks:
            write_mode = "replace" if first_chunk else "append"
            chunk.to_sql(
                name=table_name,
                con=engine,
                index=False,
                if_exists=write_mode,
                chunksize=500,
                method = "multi"#将多条数据合并到一条insert
            )
            #统计行数
            total_rows+=len(chunk)
            first_chunk=False
        print("导入成功：", table_name)
        print("导入行数：", total_rows)

except Exception as e:
    print("\n数据导入失败！")
    print("错误原因：", e)

    raise

finally:

    engine.dispose()
#销毁连接池关闭所有空闲连接，释放资源。
