"""清洗模拟电影评分，为 analysis.py 准备有效记录。"""

from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs"


def clean_ratings(ratings, movies):
    """去掉重复、缺失、越界和无法匹配电影的记录。"""
    ratings = ratings.drop_duplicates().copy()

    # 例如 "未知" 不能转成分数，先标记为缺失值，再统一清理。
    ratings["rating"] = pd.to_numeric(ratings["rating"], errors="coerce")
    ratings = ratings.dropna(subset=["userId", "movieId", "rating"])

    valid_score = ratings["rating"].between(0.5, 5)
    known_movie = ratings["movieId"].isin(movies["movieId"])
    return ratings[valid_score & known_movie]


def main():
    ratings = pd.read_csv(PROJECT_DIR / "data" / "ratings.csv")
    movies = pd.read_csv(PROJECT_DIR / "data" / "movies.csv")
    print("原始行数：", len(ratings))
    print(ratings.head())
    print("缺失值：", ratings.isna().sum())

    cleaned = clean_ratings(ratings, movies)
    print("清洗后行数：", len(cleaned))

    OUTPUT_DIR.mkdir(exist_ok=True)
    cleaned.to_csv(OUTPUT_DIR / "clean_ratings.csv", index=False)


if __name__ == "__main__":
    main()
