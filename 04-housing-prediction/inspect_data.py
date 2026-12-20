from pathlib import Path

from plotnine.data import txhousing

# 以脚本所在位置定位项目，不依赖 PyCharm 的工作目录。
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
# 读取真实数据，保留本次教学需要的列。
df = txhousing.copy()
print("原始形状：", df.shape)
print(df.head())
# isna 判断空值，sum 统计每列空值数量。
print(df.isna().sum())
selected = df[["year", "month", "city", "median"]].copy()
print(selected.describe(include="all"))
# 仅删除没有目标值的记录；特征缺失值在训练流水线中处理。
selected = selected.dropna(subset=["median"])
selected.to_csv(OUT / "selected.csv", index=False)
print("保存成功：", OUT / "selected.csv")
