"""供数据检查和训练脚本共用，只读取建模所需的乘客信息。"""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "titanic.csv"

# SibSp 是同行的兄弟姐妹和配偶人数，Parch 是同行的父母和子女人数。
NUMERIC_COLUMNS = ["Age", "Fare", "SibSp", "Parch", "Pclass"]
CATEGORY_COLUMNS = ["Sex"]


def load_passengers():
    """读取六项登船信息和已知的生存结果，跳过姓名、船票号等字段。"""
    if not DATA_PATH.exists():
        raise SystemExit("请按本目录 README.md 下载 train.csv，另存为 data/titanic.csv")

    columns = NUMERIC_COLUMNS + CATEGORY_COLUMNS + ["Survived"]
    return pd.read_csv(DATA_PATH, usecols=columns)
