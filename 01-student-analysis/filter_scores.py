from pathlib import Path

import pandas as pd

# 使用脚本所在目录定位数据，不依赖 PyCharm 的工作目录
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent / "outputs"
OUT.mkdir(exist_ok=True)

# read_excel 将 Excel 表格读取为 DataFrame（二维表格）
df = pd.read_excel(DATA / "scores.xlsx")
# head 默认查看前5行；shape 返回行数和列数
print(df.head())
print("行列数：", df.shape)
print("列名：", df.columns.tolist())
print("数据类型：", df.dtypes)
# 双层方括号选取多列，条件筛选只保留数学及格的行
print(df[["姓名", "数学"]].head())
passed = df[df["数学"] >= 60]
print("数学及格人数：", len(passed))
passed.to_excel(OUT / "数学及格名单.xlsx", index=False)
