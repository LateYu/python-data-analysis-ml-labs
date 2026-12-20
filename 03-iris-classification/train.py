from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from dataset import load_data
from sklearn.metrics import ConfusionMatrixDisplay, classification_report
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# 路径以当前文件为基准，不依赖 PyCharm 工作目录
ROOT = Path(__file__).resolve().parent
# 读取真实鸢尾花数据，四列测量值的单位都是厘米
df = load_data()
# X 是输入特征，y 是正确答案（0、1、2）
X = df.iloc[:, :4]
y = df["target"]
# 80% 用于训练，20% 用于最终测试；分层保证各类比例一致
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# 保存图片，无需弹出窗口
plt.switch_backend("Agg")

# 标准化只从训练集学习均值和标准差，避免测试数据泄漏
# KNN 根据距离最近的三个训练样本投票
model = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=3))
model.fit(X_train, y_train)
# 用从未参与训练的测试集评估
pred = model.predict(X_test)
print("准确率：", model.score(X_test, y_test))
report = classification_report(
    y_test, pred, target_names=["setosa", "versicolor", "virginica"]
)
print(report)
# 保存模型和混淆矩阵，供预测程序及网页使用
out = ROOT / "outputs"
out.mkdir(exist_ok=True)
(out / "report.txt").write_text(report, encoding="utf-8")
joblib.dump(model, out / "knn.joblib")
ConfusionMatrixDisplay.from_predictions(
    y_test, pred, display_labels=["setosa", "versicolor", "virginica"]
)
plt.tight_layout()
plt.savefig(out / "confusion.png")
plt.close()
# 新花的四个特征必须保持与训练时相同的列顺序
sample = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=X.columns)
print("预测类别编号：", model.predict(sample)[0])
