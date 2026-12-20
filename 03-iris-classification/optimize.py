from dataset import load_data
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

"""在训练集内选择邻居数，保留网页使用的固定 K=3 基线模型。"""

df = load_data()
X = df.drop(columns="target")
y = df["target"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
search = GridSearchCV(
    make_pipeline(StandardScaler(), KNeighborsClassifier()),
    {"kneighborsclassifier__n_neighbors": [3, 5, 7]},
    cv=5,
    scoring="accuracy",
)
search.fit(X_train, y_train)
for k, score in zip([3, 5, 7], search.cv_results_["mean_test_score"]):
    print(f"K={k}，五折平均准确率 {score:.2%}")
print("最优参数", search.best_params_)
print(f"测试准确率 {search.score(X_test, y_test):.2%}")
