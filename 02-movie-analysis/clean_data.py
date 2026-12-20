from pathlib import Path

import pandas as pd

# 使用脚本所在目录定位数据，不依赖 PyCharm 的工作目录
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent / "outputs"
OUT.mkdir(exist_ok=True)

# 两张表通过 movieId 建立联系：评分表记录用户打分，电影表记录名称
ratings = pd.read_csv(DATA / "ratings.csv")
movies = pd.read_csv(DATA / "movies.csv")
print("原始行数：", len(ratings))
print(ratings.head())
print("缺失值：", ratings.isna().sum())
# 完全相同的记录只保留一条
ratings = ratings.drop_duplicates()
# errors='coerce' 将无法转换为数字的内容变成缺失值 NaN
ratings["rating"] = pd.to_numeric(ratings["rating"], errors="coerce")
ratings = ratings.dropna(subset=["userId", "movieId", "rating"])
# 评分必须在0.5到5之间；不存在的电影编号也不能保留
ratings = ratings[ratings["rating"].between(0.5, 5)]
ratings = ratings[ratings["movieId"].isin(movies["movieId"])]
print("清洗后行数：", len(ratings))
ratings.to_csv(OUT / "clean_ratings.csv", index=False)
