"""训练决策树，评估生存分类结果，并画出模型的判断过程。"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
from passenger_data import CATEGORY_COLUMNS, NUMERIC_COLUMNS, load_passengers
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    classification_report,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def split_passengers():
    """留出 20% 的乘客做测试，让两组乘客的生存比例接近。"""
    passengers = load_passengers().dropna(subset=["Survived"])
    features = passengers[NUMERIC_COLUMNS + CATEGORY_COLUMNS]
    survived = passengers["Survived"]  # 0 表示未生存，1 表示生存。

    return train_test_split(
        features,
        survived,
        test_size=0.2,
        random_state=42,
        stratify=survived,
    )


def build_model():
    """为不同类型的列选择填补方式，再用处理后的数据训练决策树。"""
    # 数值缺失时用中位数，文字缺失时用最常见的类别。
    numeric_steps = SimpleImputer(strategy="median")
    category_steps = Pipeline(
        [
            ("fill", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessing = ColumnTransformer(
        [
            ("num", numeric_steps, NUMERIC_COLUMNS),
            ("cat", category_steps, CATEGORY_COLUMNS),
        ]
    )

    # 将树的深度限制为 4，减少模型对少数训练样本的过度拟合。
    tree = DecisionTreeClassifier(max_depth=4, random_state=42)
    return Pipeline(
        [
            ("prep", preprocessing),
            ("model", tree),
        ]
    )


def evaluate(actual, predicted):
    """保存分类报告和混淆矩阵，检查两类乘客各有多少人被分错。"""
    accuracy = accuracy_score(actual, predicted)
    details = classification_report(actual, predicted, zero_division=0)
    report = f"Accuracy: {accuracy}\n{details}"
    print(report)
    (OUTPUT_DIR / "report.txt").write_text(report, encoding="utf-8")

    # 第二行第一列表示实际生存、却被模型判为未生存的人数。
    ConfusionMatrixDisplay.from_predictions(
        actual, predicted, display_labels=["No", "Yes"], cmap="Blues"
    )
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "evaluation.png", dpi=150)
    plt.close()


def save_tree(model):
    """画出训练好的决策树，沿着分支可以查看每一步的判断条件。"""
    # 一个类别字段经编码后可能变成多列，图中要使用转换后的列名。
    feature_names = model.named_steps["prep"].get_feature_names_out()
    tree = model.named_steps["model"]

    plt.figure(figsize=(15, 7))
    plot_tree(
        tree,
        feature_names=feature_names,
        class_names=["No", "Yes"],
        filled=True,
        fontsize=7,
    )
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "tree.png", dpi=140)
    plt.close()


def main():
    plt.switch_backend("Agg")
    OUTPUT_DIR.mkdir(exist_ok=True)

    X_train, X_test, y_train, y_test = split_passengers()
    print("训练集和测试集的记录数：", len(X_train), len(X_test))

    # 先划分再训练，填补缺失值所用的统计量也只从训练集计算。
    model = build_model()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    evaluate(y_test, predictions)
    save_tree(model)
    joblib.dump(model, OUTPUT_DIR / "tree.joblib")


if __name__ == "__main__":
    main()
