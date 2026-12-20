from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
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

# 以脚本所在位置定位项目，不依赖 PyCharm 的工作目录。
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

plt.switch_backend("Agg")
# 只使用登船时可以知道的特征，不使用姓名、船票编号等字段。
path = ROOT / "data/titanic.csv"
if not path.exists():
    raise SystemExit("请按本目录 README.md 下载 train.csv，另存为 data/titanic.csv")
df = pd.read_csv(
    path, usecols=["Pclass", "Sex", "Age", "Fare", "SibSp", "Parch", "Survived"]
)
num = ["Age", "Fare", "SibSp", "Parch", "Pclass"]
cat = ["Sex"]
X = df[num + cat]
y = df["Survived"]  # 0 未生存，1 生存
# stratify 保持两组生存比例接近；固定种子便于复现实验。
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
prep = ColumnTransformer(
    [
        ("num", SimpleImputer(strategy="median"), num),
        (
            "cat",
            Pipeline(
                [
                    ("fill", SimpleImputer(strategy="most_frequent")),
                    ("encode", OneHotEncoder(handle_unknown="ignore")),
                ]
            ),
            cat,
        ),
    ]
)
# 限制树深度，避免记住训练集的细节。
model = Pipeline(
    [("prep", prep), ("model", DecisionTreeClassifier(max_depth=4, random_state=42))]
)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print("训练/测试：", len(X_train), len(X_test))
report = (
    "Accuracy: "
    + str(accuracy_score(y_test, pred))
    + "\n"
    + classification_report(y_test, pred, zero_division=0)
)
print(report)
(OUT / "report.txt").write_text(report)
ConfusionMatrixDisplay.from_predictions(
    y_test, pred, display_labels=["No", "Yes"], cmap="Blues"
)
plt.tight_layout()
plt.savefig(OUT / "evaluation.png", dpi=150)
plt.close()
plt.figure(figsize=(15, 7))
plot_tree(
    model.named_steps["model"],
    feature_names=model.named_steps["prep"].get_feature_names_out(),
    class_names=["No", "Yes"],
    filled=True,
    fontsize=7,
)
plt.tight_layout()
plt.savefig(OUT / "tree.png", dpi=140)
plt.close()
joblib.dump(model, OUT / "tree.joblib")
