from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# 使用脚本所在目录定位数据，不依赖 PyCharm 的工作目录
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent / "outputs"
OUT.mkdir(exist_ok=True)

# 使用非交互式后端，机房无图形窗口时也能保存图片

plt.switch_backend("Agg")

# 先运行 clean_data.py 生成清洗结果
if not (OUT / "clean_ratings.csv").exists():
    raise SystemExit("请先运行 clean_data.py")
ratings = pd.read_csv(OUT / "clean_ratings.csv")
movies = pd.read_csv(DATA / "movies.csv")
# merge 按共同编号连接两张表；每条评分对应一部电影
df = ratings.merge(movies, on="movieId", how="inner", validate="many_to_one")
# groupby 将同一电影的评分放在一组，agg 同时计算均值和次数
rank = (
    df.groupby(["movieId", "title"])["rating"]
    .agg(mean_rating="mean", count="size")
    .reset_index()
)
# 至少5条评分才参与排名，避免少量评分误导
rank = rank[rank["count"] >= 5].sort_values(
    ["mean_rating", "count", "movieId"], ascending=[False, False, True]
)
rank.to_csv(OUT / "ranking.csv", index=False)
print(rank.head(10))
# 以编号作为图表标签，完整片名可在 CSV 中查看
top = rank.head(10)
plt.barh(top["movieId"].astype(str), top["mean_rating"], color="teal")
plt.gca().invert_yaxis()
plt.xlim(0, 5)
plt.xlabel("Mean rating")
plt.ylabel("Movie ID")
plt.tight_layout()
plt.savefig(OUT / "top10.png", dpi=150)
plt.close()
# 类型统计：这里计算每个类型所有评分记录的平均值
genre = df.groupby("genre")["rating"].agg(mean_rating="mean", count="size")
genre.to_csv(OUT / "genre.csv")
plt.bar(genre.index, genre["mean_rating"], color="steelblue")
plt.ylim(0, 5)
plt.ylabel("Mean rating")
plt.tight_layout()
plt.savefig(OUT / "genre.png", dpi=150)
plt.close()
