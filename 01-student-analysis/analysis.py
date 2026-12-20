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

# 读取原始成绩；三个科目均为百分制
df = pd.read_excel(DATA / "scores.xlsx")
subjects = ["语文", "数学", "英语"]
# axis=1 表示横向计算每一位学生；axis=0 表示按列计算
df["总分"] = df[subjects].sum(axis=1)
df["平均分"] = df[subjects].mean(axis=1).round(2)
# 布尔值 True 当作1，False 当作0，均值即及格比例
pass_rate = (df[subjects] >= 60).mean() * 100
print("各科及格率（%）：", pass_rate.round(2))
print("各科平均分：", df[subjects].mean().round(2))
# ascending=False 表示从大到小排序
df = df.sort_values("总分", ascending=False)
df.to_excel(OUT / "成绩分析结果.xlsx", index=False)
# 使用英文图表标签避免不同电脑缺少中文字体
plt.bar(["Chinese", "Math", "English"], df[subjects].mean(), color="steelblue")
plt.ylim(0, 100)
plt.ylabel("Mean score")
plt.tight_layout()
plt.savefig(OUT / "mean_scores.png", dpi=150)
plt.close()
# 分数段使用直方图观察分布
plt.hist(df["平均分"], bins=[0, 60, 70, 80, 90, 100], edgecolor="white")
plt.xlabel("Student mean score")
plt.ylabel("Count")
plt.savefig(OUT / "distribution.png", dpi=150)
plt.close()
# 按班级计算数学及格率（进阶）
print(df.assign(数学及格=df["数学"] >= 60).groupby("班级")["数学及格"].mean() * 100)
