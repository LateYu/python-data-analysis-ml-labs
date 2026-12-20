# 04 · 用过去的交易记录预测城市月度房价中位数

[返回项目首页](../README.md) · [评估指标](outputs/metrics.csv) · [应用截图](../assets/housing-demo.png)

数据取自 plotnine 内置的 [txhousing](https://ggplot2.tidyverse.org/reference/txhousing.html)。每条记录对应得克萨斯州一个城市的一个月份，目标为当月房屋成交价中位数，单位为美元。模型仅用于历史回测。

```bash
python 04-housing-prediction/inspect_data.py
python 04-housing-prediction/train.py
python -m streamlit run 04-housing-prediction/app.py
```

剔除缺少目标值的记录后，用 2014 年前的 7,118 条记录训练，保留 2014–2015 年的 868 条记录测试。两个模型都只使用年份、月份和城市。城市采用独热编码，预处理只在训练数据上拟合。

| 模型 | MAE（美元） | RMSE（美元） | R² |
| --- | ---: | ---: | ---: |
| 线性回归 | 18,973 | 25,496 | 0.686 |
| 随机森林 | 27,983 | 34,754 | 0.416 |

![横轴为实际中位数，纵轴为预测中位数，虚线表示两者相等](outputs/evaluation.png)

散点越接近虚线，预测越准确。线性回归的平均绝对误差低约 9,009 美元。一个可能原因是线性模型能沿年份趋势外推，而回归树在叶节点内取训练样本均值。可以用多个年份做滚动回测，检查优势是否稳定。

网页选定城市和月份后，可切换 Linear 与 Forest 比较同一条输入。预测对象为城市月度统计量，不适用于单套住宅估价。
