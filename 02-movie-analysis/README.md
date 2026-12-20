# 02 · 如何让电影评分榜更可靠？

[返回项目首页](../README.md) · [电影表](data/movies.csv) · [评分表](data/ratings.csv)

模拟评分表有 247 条记录，清洗后留下 240 条。示例电影 12 以 16 次评分、均分 3.97 位列第一。结果仅用于演示，不能推断真实观众偏好。

```bash
python 02-movie-analysis/clean_data.py
python 02-movie-analysis/analysis.py
```

先去重，将评分转为数值，再排除关键字段缺失、评分超出 0.5–5 和电影编号无效的记录。第二步读取 `outputs/clean_ratings.csv`，按 `movieId` 多对一关联电影表。

| 电影评分前十名 | 各类型评分 |
| --- | --- |
| ![按电影编号标注的评分排名](outputs/top10.png) | ![各类型平均评分](outputs/genre.png) |

- 排行榜要求至少 5 条评分，均分相同时优先展示评分次数更多的电影，再按编号升序排列。片名见运行生成的 `outputs/ranking.csv`。
- 类型均分按每条评分计算，因此热门电影权重更高。可将结果和每部电影等权时的均分比较，观察排名是否变化。
