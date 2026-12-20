"""训练 KNN 分类器，检查分类效果，并保存网页预测所需的模型。"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from dataset import FEATURES, SPECIES, load_data, split_data
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    classification_report,
)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def evaluate(y_test, predictions):
    """比较真实品种和预测品种，找出最容易混淆的类别。"""
    accuracy = accuracy_score(y_test, predictions)
    report = classification_report(y_test, predictions, target_names=SPECIES)
    print(f"测试准确率：{accuracy:.2%}")
    print(report)
    (OUTPUT_DIR / "report.txt").write_text(report, encoding="utf-8")

    # 混淆矩阵的行是真实类别，列是预测类别。对角线上的样本预测正确。
    ConfusionMatrixDisplay.from_predictions(y_test, predictions, display_labels=SPECIES)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "confusion.png")
    plt.close()


def main():
    plt.switch_backend("Agg")
    OUTPUT_DIR.mkdir(exist_ok=True)

    flowers = load_data()
    X_train, X_test, y_train, y_test = split_data(flowers)

    # 先把四项测量值缩放到相近的尺度，再找距离最近的三个样本投票。
    # 把两步放在一起保存，网页预测时就能沿用训练时的均值和标准差。
    model = make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=3),
    )
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    evaluate(y_test, predictions)
    joblib.dump(model, OUTPUT_DIR / "knn.joblib")

    # 用网页的默认输入试一次。即使只有一朵花，也要传入一行四列的表格。
    example = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=FEATURES)
    species_id = model.predict(example)[0]
    print(f"示例预测：{species_id}（{SPECIES[species_id]}）")


if __name__ == "__main__":
    main()
