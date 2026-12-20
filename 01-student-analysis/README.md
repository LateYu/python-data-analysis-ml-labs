# 01 · 两个班的数学及格率差多少？

[返回项目首页](../README.md) · [模拟成绩表](data/scores.xlsx)

40 名模拟学生分属两个班，数学达到 60 分的有 28 人。全体及格率为 70%，一班为 75%，二班为 65%，相差 **10 个百分点**。样本只用于演示统计方法。

在仓库根目录运行以下命令。两个脚本均读取原表，可以分别运行。

```bash
python 01-student-analysis/filter_scores.py
python 01-student-analysis/analysis.py
```

`filter_scores.py` 按数学分数筛选及格名单。`analysis.py` 计算每人的总分与平均分，按总分降序导出 Excel，并按班级统计及格率。结果写到本项目的 `outputs/`。

| 三科平均成绩 | 学生个人平均分分布 |
| --- | --- |
| ![语文、数学、英语均分](outputs/mean_scores.png) | ![个人平均分分段人数](outputs/distribution.png) |

直方图中第一组覆盖 0–60 分，其余组宽为 10 分。读图时比较各组人数，组间跨度不同。
