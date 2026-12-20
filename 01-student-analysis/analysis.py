"""计算个人成绩、各科及格率和班级数学及格率，导出排名与图表。"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs"

# 图表直接保存到文件，运行时无需打开绘图窗口。
plt.switch_backend("Agg")


SUBJECTS = ["语文", "数学", "英语"]


def print_statistics(scores):
    # 每列代表一科。True 按 1 计算，False 按 0 计算，所以均值就是及格比例。
    passed = scores[SUBJECTS] >= 60
    pass_rates = passed.mean() * 100
    print("各科及格率（%）：", pass_rates.round(2))
    print("各科平均分：", scores[SUBJECTS].mean().round(2))

    math_by_class = passed["数学"].groupby(scores["班级"])
    print("各班数学及格率（%）：", math_by_class.mean() * 100)


def save_charts(scores):
    """柱状图比较科目，直方图展示学生平均分的分布。"""
    # 英文标签与 SUBJECTS 顺序一致，避免部分电脑缺少中文字体。
    subject_means = scores[SUBJECTS].mean()
    plt.bar(["Chinese", "Math", "English"], subject_means, color="steelblue")
    plt.ylim(0, 100)
    plt.ylabel("Mean score")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "mean_scores.png", dpi=150)
    plt.close()

    # 低于 60 分的学生归为一组，及格后每 10 分一组。
    score_ranges = [0, 60, 70, 80, 90, 100]
    plt.hist(scores["平均分"], bins=score_ranges, edgecolor="white")
    plt.xlabel("Student mean score")
    plt.ylabel("Count")
    plt.savefig(OUTPUT_DIR / "distribution.png", dpi=150)
    plt.close()


def main():
    scores = pd.read_excel(PROJECT_DIR / "data" / "scores.xlsx")

    # axis=1 表示沿着同一行计算，即一次统计一名学生的三科成绩。
    scores["总分"] = scores[SUBJECTS].sum(axis=1)
    scores["平均分"] = scores[SUBJECTS].mean(axis=1).round(2)
    print_statistics(scores)

    OUTPUT_DIR.mkdir(exist_ok=True)
    ranking = scores.sort_values("总分", ascending=False)
    ranking.to_excel(OUTPUT_DIR / "成绩分析结果.xlsx", index=False)
    save_charts(ranking)


if __name__ == "__main__":
    main()
