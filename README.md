# Python 数据分析与机器学习实战

**5 个项目 · 3 个交互应用 · Python 3.11**

从 247 条电影评分里筛出可信的排行榜，到用历史交易记录预测城市房价，这里用五组数据演示如何清洗数据、比较模型、读懂误差，并把预测做成可交互的 Streamlit 应用。

[本地安装](docs/installation.md) · [常见问题](docs/troubleshooting.md) · [依赖版本](requirements.txt)

## 应用预览

点击截图查看原图。每个项目的说明里都有运行命令、数据来源和评估图表。

| [城市房价预测](04-housing-prediction/) | [鸢尾花分类](03-iris-classification/) | [泰坦尼克号生存分类](05-titanic-prediction/) |
| :---: | :---: | :---: |
| [![选择城市和月份，比较两种模型](assets/housing-demo.png)](assets/housing-demo.png) | [![调整花萼与花瓣尺寸，查看邻居投票](assets/iris-demo.png)](assets/iris-demo.png) | [![输入历史乘客特征，查看决策树分类](assets/titanic-demo.png)](assets/titanic-demo.png) |
| 切换线性回归与随机森林 | 查看三个近邻如何投票 | 观察舱位等特征对分类的影响 |

## 五个项目分别回答什么问题？

| 项目 | 方法 | 本次运行结果 |
| --- | --- | --- |
| [01 · 学生成绩](01-student-analysis/) | Pandas、Excel、分组统计 | 40 名模拟学生中有 28 人数学及格，两班及格率相差 10 个百分点 |
| [02 · 电影评分](02-movie-analysis/) | 去重、关联、聚合排名 | 247 条模拟评分清洗后保留 240 条，至少 5 条评分才参与排名 |
| [03 · 鸢尾花](03-iris-classification/) | 标准化、KNN、五折交叉验证 | K=5 的验证分最高，但与 K=3 在测试集上同为 28/30 |
| [04 · 得州房价](04-housing-prediction/) | 时间划分、独热编码、回归对比 | 线性回归平均绝对误差约 18,973 美元，低于随机森林的 27,983 美元 |
| [05 · 泰坦尼克号](05-titanic-prediction/) | 缺失值填补、决策树、混淆矩阵 | 总体准确率 77.65%，生存者召回率约 51% |

## 先运行一个应用

鸢尾花数据随 scikit-learn 提供，无需单独下载。以下命令适用于 macOS 和 Linux，Windows 用户可参考 [PowerShell 安装步骤](docs/installation.md)。

```bash
git clone https://github.com/LateYu/python-data-analysis-ml-labs.git
cd python-data-analysis-ml-labs
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python 03-iris-classification/train.py
python -m streamlit run 03-iris-classification/app.py
```

打开终端显示的本地地址，保留默认花朵尺寸，点击「开始预测」。预期显示 **山鸢尾**，三个邻居投票一致。按 Ctrl+C 停止服务。

## 如何读模型结果

| [房价回测](04-housing-prediction/outputs/metrics.csv) | [生存分类](05-titanic-prediction/outputs/report.txt) |
| --- | --- |
| ![两种模型的实际值与预测值对照](04-housing-prediction/outputs/evaluation.png) | ![生存分类的混淆矩阵](05-titanic-prediction/outputs/evaluation.png) |
| 用 2014 年前的数据训练，再预测 2014–2015 年。散点越靠近虚线，城市月度房价中位数的预测越准。 | 看第二行，69 名生存者中有 34 名被分错。仅看准确率容易忽略这部分误差。 |

## 数据与复现

- 前两个项目附带模拟教学数据。鸢尾花和得州房价分别读取 scikit-learn 与 plotnine 内置数据。
- Titanic 原始数据需[单独准备](05-titanic-prediction/README.md)。无需下载数据也可以查看分类报告与[决策树](05-titanic-prediction/outputs/tree.png)。
- 各项目说明中的命令均从仓库根目录执行。`outputs/` 保留评估图和指标，运行脚本会重新生成结果。模型文件由本地训练生成，请只加载自己训练的模型。
- 数值来自固定划分下的实验。房价与生存预测均用于历史数据教学。
