## 1.项目介绍

本项目基于 Olist 巴西电商平台数据，使用 Python、Pandas、MySQL 和 Matplotlib，对电商平台的销售情况、商品类别表现以及物流配送情况进行数据分析。

通过数据清洗、数据库管理、SQL 业务分析和数据可视化，挖掘平台销售趋势、商品类别销售表现以及物流配送效率，为电商业务分析提供数据支持。

## 数据来源

本项目使用的数据来源于 Kaggle 公开数据集：

数据集名称： Brazilian E-Commerce Public Dataset by Olist

数据来源： Kaggle

下载地址： https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## 2.项目分析目标

- 分析电商平台整体销售情况及月度销售趋势。
- 识别销售额较高的商品类别。
- 分析订单配送时长分布。
- 研究不同月份的物流延迟率变化。
- 通过数据可视化展示分析结果。

## 3.技术栈

| 技术 | 应用 |
|---|---|
| Python | 数据处理与分析 |
| Pandas | 数据读取、清洗和转换 |
| MySQL | 数据存储与管理 |
| SQLAlchemy | Python 与 MySQL 数据库连接 |
| PyMySQL | MySQL 数据库驱动 |
| Matplotlib | 数据可视化 |
| Git / GitHub | 项目版本管理 |

## 4.项目文件结构

```text
Ecommerce_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── reports/
│   ├── monthly_delay_rate.png
│   ├── monthly_sales_trend.png
│   ├── top10_category_sales.png
│   └── Olist_Data_Analysis_Report.md
│
├── sql/
│   ├── 01_database_setup.sql
│   ├── 02_data_quality.sql
│   ├── 03_sales_analysis.sql
│   └── 04_logistics_analysis.sql
│
├── src/
│   ├── 01_data_overview.py
│   ├── 02_data_cleaning.py
│   ├── 03_load_mysql.py
│   └── 05_visualization.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## 5.数据处理流程

本项目采用 Python 与 MySQL 相结合的分析流程：

1. 使用 Pandas 读取原始 CSV 数据。
2. 检查数据缺失值、重复值及数据类型。
3. 根据业务含义处理缺失值和重复数据。
4. 对日期字段进行类型转换。
5. 将清洗后的数据导入 MySQL。
6. 使用 SQL 进行销售和物流业务分析。
7. 使用 Pandas 读取 SQL 查询结果。
8. 使用 Matplotlib 绘制分析图表。

## 6.SQL 业务分析

项目主要包含四个 SQL 分析模块：

- **数据库初始化：** 创建 ecommerce 数据库，检查数据库及数据表。
- **数据质量分析：** 检查数据缺失值、重复记录等问题。
- **销售情况分析：** 分析平台订单状态、商品类别销售额及月度销售趋势。
- **物流情况分析：** 分析订单配送时长分布及月度物流延迟率。

## 7.Python 数据可视化

### 7.1月度物流延迟率趋势分析

![月度物流延迟率](reports/monthly_delay_rate.png)

通过月度延迟率折线图观察不同月份的物流配送表现，识别延迟率较高的月份。

### 7.2商品类别销售额 TOP 10

![商品类别销售额TOP10](reports/top10_category_sales.png)

通过横向柱状图比较不同商品类别的销售额，识别销售额较高的商品类别。

### 7.3月度销售趋势分析

![月度销售趋势](reports/monthly_sales_trend.png)

通过月度销售额折线图观察平台销售额随时间的变化趋势。

## 8.Power BI 看板｜物流延迟异常复盘

![Olist 物流延迟异常复盘看板](reports/olist_logistics_dashboard.png)

2018 年 3 月，平台物流延迟率从 2 月的 **15.99%** 升至 **21.36%**，上升 **5.37 个百分点**，延迟订单增加 **448 笔**。

按收货州拆分后，**SP 和 MG 的延迟单增量排在前两位**，因此建议优先查看这两个州的配送明细。

## 9.项目分析报告

详细分析过程、SQL 查询结果、图表解读及分析结论请查看：

[查看完整项目报告](reports/Olist_Data_Analysis_Report.md)

## 10.项目局限性

- 数据时间范围有限，分析结果主要反映数据覆盖期间的平台表现。
- 部分月份订单数量较少，可能影响月度指标的稳定性。
- 物流延迟率主要依据实际送达时间与预计送达时间进行计算。
- 当前分析以描述性统计为主，尚未进一步建立销售预测或物流延迟预测模型。

## 11.环境配置

安装项目依赖：

```bash
pip install -r requirements.txt
```

根据 `.env.example` 创建本地 `.env` 文件，并配置自己的 MySQL 连接信息。

准备好 Olist 数据集后，按照数据处理、MySQL 导入、SQL 分析和 Python 可视化的顺序运行项目。

注意：真实数据库配置文件 `.env` 不应上传至公开仓库。
