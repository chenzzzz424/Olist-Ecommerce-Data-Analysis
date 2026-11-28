import pandas as pd
import os
import glob

# 获取数据文件夹路径
data_path = r"C:\Users\cbh05\PycharmProjects\pythonProject5\Ecommerce_Analytics\data\raw"

# 获取所有 CSV 文件
csv_files = glob.glob(os.path.join(data_path, "*.csv"))

# 输出文件数量
print("数据文件数量：", len(csv_files))
# 9个
# 遍历所有 CSV 文件
for file in csv_files:

    # 读取 CSV
    df = pd.read_csv(file, low_memory=False)

    # 输出文件名称
    print("\n文件名称：", os.path.basename(file))

    # 输出数据规模
    print("数据规模：", df.shape)

    # 输出字段名称
    print("字段名称：", df.columns.tolist())

    # 输出前五行
    print("数据预览：")
    print(df.head())

    #缺失值统计
    print("缺失值统计：")
    print(df.isnull().sum())