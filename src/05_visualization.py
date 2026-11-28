#python连接MySQL
import pandas as pd
import matplotlib.pyplot as plt
import os

from pathlib import Path
from dotenv import load_dotenv
from matplotlib import rcParams
from sqlalchemy import create_engine,URL
from sqlalchemy.testing.config import db_url
from sympy import rotations
from sympy.abc import alpha
from torch.backends.quantized import engine

from pathlib import Path

# 获取项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# 设置图片保存目录
report_dir = PROJECT_ROOT / 'reports'

# 自动创建文件夹
report_dir.mkdir(parents=True, exist_ok=True)
#1.获取项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[1]
#2.加载环境变量
load_dotenv(PROJECT_ROOT / ".env")
#3.创建数据库连接地址
db_url=URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)
#4.创建数据库引擎
engine=create_engine(
    db_url,
    pool_pre_ping=True
)
#5.连接测试
with engine.connect() as conn:
    print("连接成功")

#6.测试连接代码
    sql="""
    select date_format(
    order_purchase_timestamp,
    '%%Y-%%m') as purchase_month,
    count(*) as delivered_orders,
    sum(case 
        when order_delivered_customer_date>
        order_estimated_delivery_date
        then 1
        else 0
        end
    ) as delayed_orders,
    round(sum(
    case
        when order_delivered_customer_date>
        order_estimated_delivery_date
        then 1
        else 0
        end
    )* 100.0/count(*),2
    ) as delay_rate
    from orders
    where orders.order_status="delivered"
    and orders.order_estimated_delivery_date is not null
    and order_delivered_customer_date is not null
    and order_purchase_timestamp IS NOT NULL
    group by purchase_month
    order by purchase_month;
    """
#7.Pandas获取SQL查询结果
df=pd.read_sql(sql,con=engine)
#查询输出

print(df)
#8.查看前5行
print(df.head())
df.info()
#数据可视化
plt.rcParams['font.sans-serif']=['Microsoft YaHei']
plt.rcParams['axes.unicode_minus']=False

plt.figure(figsize=(12,6))

#折线图
plt.plot(
    df['purchase_month'],
    df['delay_rate'],
    marker='o',
    linewidth=2,
    label='物流延迟率'
)
plt.title('月度延迟率趋势分析')

plt.xlabel('订单月份')
plt.ylabel('物流延迟率（%）')

plt.grid(alpha=0.3)

plt.legend()

plt.xticks(rotation=45)

plt.tight_layout()

#保存图片
plt.savefig(
    PROJECT_ROOT / 'reports' /'monthly_delay_rate.png',
    dpi=300,
    bbox_inches='tight'
)

plt.show()
#第二张图
#商品类别销售额前10名
#mysql查询
sql_product="""
select 
p.product_category_name,
count(*) as sales_quantity,
round(sum(oi.price),2) as total_sales
from order_items oi
join products p 
on oi.product_id=p.product_id
where p.product_category_name is not null
group by p.product_category_name
order by total_sales desc 
limit 10;
"""
#2.Pandas读取结果
df_product=pd.read_sql(sql_product,con=engine)
#3.查询结果
print("\n商品类别销售额TOP10：")
print(df_product)
#4.数据排序
plot_df = df_product.sort_values(
    by='total_sales',
    ascending=True
)
#5.创建画布
plt.figure(figsize=(12,7))
#6.绘制横向柱状图
bars = plt.barh(
    plot_df['product_category_name'],
    plot_df['total_sales']
)
# 7. 显示数值
plt.bar_label(bars, fmt='%.0f', padding=3)

# 8. 设置标题
plt.title('商品类别销售额TOP10分析')

# 9. 设置坐标轴
plt.xlabel('销售额')
plt.ylabel('商品类别')

# 10. 添加网格
plt.grid(axis='x', alpha=0.3)

# 11. 自动调整布局
plt.tight_layout()

# 12. 保存图片
plt.savefig(
    report_dir / 'top10_category_sales.png',
    dpi=300,
    bbox_inches='tight'
)

# 13. 显示图表
plt.show()

# ============================
# 第三张图：月度销售趋势图
# ============================

sql_sales_trend = """
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%%Y-%%m') AS sales_month,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(SUM(p.payment_value), 2) AS total_sales
FROM orders o
JOIN payments p
ON o.order_id = p.order_id
WHERE o.order_status = 'delivered'
AND o.order_purchase_timestamp IS NOT NULL
GROUP BY sales_month
ORDER BY sales_month;
"""

df_sales_trend = pd.read_sql(sql_sales_trend, con=engine)

print("\\n月度销售趋势数据：")
print(df_sales_trend)

plt.figure(figsize=(12, 6))

plt.plot(
    df_sales_trend['sales_month'],
    df_sales_trend['total_sales'],
    marker='o',
    linewidth=2,
    label='月销售额'
)

plt.title('月度销售趋势分析')
plt.xlabel('月份')
plt.ylabel('销售额')
plt.grid(alpha=0.3)
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    report_dir / 'monthly_sales_trend.png',
    dpi=300,
    bbox_inches='tight'
)

plt.show()
#关闭数据引擎
engine.dispose()