"""统一鸢尾花的特征名称和数据划分，让训练与调参使用相同的样本。"""

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# 前两列描述花萼，后两列描述花瓣，单位都是厘米。
FEATURES = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
SPECIES = ["setosa", "versicolor", "virginica"]


def load_data():
    """把内置数据读成表格，最后一列 target 是花的类别编号。"""
    flowers = load_iris(as_frame=True).frame
    flowers.columns = [*FEATURES, "target"]
    return flowers


def split_data(flowers):
    """按 8:2 划分数据，依次返回训练特征、测试特征、训练标签和测试标签。"""
    measurements = flowers[FEATURES]
    species = flowers["target"]

    # stratify 让两组中各类花的比例接近。固定随机种子方便复现实验。
    return train_test_split(
        measurements,
        species,
        test_size=0.2,
        stratify=species,
        random_state=42,
    )
