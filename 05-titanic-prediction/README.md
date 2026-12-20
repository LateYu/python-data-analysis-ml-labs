# 05 · 决策树漏掉了多少生存者？

[返回项目首页](../README.md) · [分类报告](outputs/report.txt) · [决策树大图](outputs/tree.png) · [应用截图](../assets/titanic-demo.png)

### 准备数据

在 [Kaggle Titanic 数据页](https://www.kaggle.com/competitions/titanic/data) 按页面要求获取带有 `Survived` 列的 `train.csv`，将其另存为 `05-titanic-prediction/data/titanic.csv`。原始乘客表未随仓库分发。参考结果使用课程本地的 891 行 Titanic 样例，数据版本不同可能影响结果。

```bash
python 05-titanic-prediction/inspect_data.py
python 05-titanic-prediction/train.py
python -m streamlit run 05-titanic-prediction/app.py
```

模型使用舱位、性别、年龄、票价及两项同行亲属人数。以随机种子 42 按标签分层划分 712 条训练记录和 179 条测试记录。训练流水线填补缺失值、编码性别，并把决策树最大深度限制为 4。

![测试集混淆矩阵，行表示真实类别，列表示预测类别](outputs/evaluation.png)

模型答对 139/179，准确率为 **77.65%**。69 名实际生存者中，模型识别出 35 名，漏掉 34 名。若关注能否找出生存者，约 51% 的召回率比总体准确率更能说明局限。

网页的概率来自决策树叶节点内的类别比例。即便示例显示 100%，也不能据此推断个人在现实中的生存机会。
