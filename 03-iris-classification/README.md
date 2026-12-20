# 03 · 增加邻居数能改善鸢尾花分类吗？

[返回项目首页](../README.md) · [分类报告](outputs/report.txt) · [应用截图](../assets/iris-demo.png)

使用 scikit-learn 内置的 Iris 数据，按花萼和花瓣的长、宽区分三种鸢尾花。150 个样本按类别分层抽样，120 个训练，30 个测试，随机种子为 42。

```bash
python 03-iris-classification/inspect_data.py
python 03-iris-classification/train.py
python 03-iris-classification/optimize.py
python -m streamlit run 03-iris-classification/app.py
```

KNN 用距离寻找相近的样本。为了避免量纲和取值范围影响距离，先用 `StandardScaler` 标准化。把标准化和分类器放进同一条流水线，可以让每折只从训练部分学习均值和标准差。

| 邻居数 K | 训练集五折平均准确率 |
| ---: | ---: |
| 3 | 95.83% |
| 5 | 96.67% |
| 7 | 95.83% |

`optimize.py` 选出 K=5。它和网页使用的 K=3 在独立测试集上均答对 28/30。调参不会覆盖网页模型。测试集每错一个样本，准确率就会变化约 3.33 个百分点。

![K=3 的混淆矩阵，两个 virginica 样本被分为 versicolor](outputs/confusion.png)

网页输入单位为厘米。柱状图显示最近三个邻居的投票比例，不能据此判断预测的可靠程度。
