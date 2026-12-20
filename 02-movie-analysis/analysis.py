"""读取清洗后的评分，生成电影排行榜和各类型的评分统计。"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs"

# 图表直接保存到文件，运行时无需打开绘图窗口。
plt.switch_backend("Agg")


def rank_movies(ratings):
    """至少有 5 条评分的电影才能上榜，减少个别高分的影响。"""
    by_movie = ratings.groupby(["movieId", "title"])["rating"]
    summary = by_movie.agg(mean_rating="mean", count="size").reset_index()
    eligible = summary[summary["count"] >= 5]

    # 均分相同时，评分次数多的排在前面。两项都相同就按编号升序排列。
    return eligible.sort_values(
        ["mean_rating", "count", "movieId"],
        ascending=[False, False, True],
    )


def save_charts(top_movies, genre_stats):
    # 编号作为文字显示，避免绘图库把编号当成连续数值。
    movie_ids = top_movies["movieId"].astype(str)
    plt.barh(movie_ids, top_movies["mean_rating"], color="teal")
    plt.gca().invert_yaxis()  # 让第一名出现在最上方。
    plt.xlim(0, 5)
    plt.xlabel("Mean rating")
    plt.ylabel("Movie ID")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top10.png", dpi=150)
    plt.close()

    plt.bar(genre_stats.index, genre_stats["mean_rating"], color="steelblue")
    plt.ylim(0, 5)
    plt.ylabel("Mean rating")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "genre.png", dpi=150)
    plt.close()


def main():
    ratings_path = OUTPUT_DIR / "clean_ratings.csv"
    if not ratings_path.exists():
        raise SystemExit("请先运行 clean_data.py")

    ratings = pd.read_csv(ratings_path)
    movies = pd.read_csv(PROJECT_DIR / "data" / "movies.csv")

    # 一部电影可以有多条评分，但电影表里的编号必须唯一，避免重复计数。
    movie_ratings = ratings.merge(movies, on="movieId", validate="many_to_one")
    ranking = rank_movies(movie_ratings)
    top_movies = ranking.head(10)
    print(top_movies)

    # 每条评分的权重相同，因此评价次数多的电影对类型均分影响更大。
    by_genre = movie_ratings.groupby("genre")["rating"]
    genre_stats = by_genre.agg(mean_rating="mean", count="size")

    ranking.to_csv(OUTPUT_DIR / "ranking.csv", index=False)
    genre_stats.to_csv(OUTPUT_DIR / "genre.csv")
    save_charts(top_movies, genre_stats)


if __name__ == "__main__":
    main()
