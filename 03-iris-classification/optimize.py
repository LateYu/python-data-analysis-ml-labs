"""比较不同邻居数的分类效果，不覆盖网页使用的 K=3 模型。"""

from dataset import load_data, split_data
from sklearn.model_selection import GridSearchCV
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main():
    flowers = load_data()
    X_train, X_test, y_train, y_test = split_data(flowers)

    # 每轮用四份训练、一份验证。标准化也要在每轮的训练部分重新计算。
    model = make_pipeline(StandardScaler(), KNeighborsClassifier())
    candidates = [3, 5, 7]

    # 双下划线左边是流水线中的步骤名，右边是要调整的参数名。
    search = GridSearchCV(
        model,
        param_grid={"kneighborsclassifier__n_neighbors": candidates},
        cv=5,
        scoring="accuracy",
    )
    search.fit(X_train, y_train)

    mean_scores = search.cv_results_["mean_test_score"]
    for neighbors, score in zip(candidates, mean_scores):
        print(f"K={neighbors}，五折平均准确率 {score:.2%}")

    # 选好 K 后才使用测试集，避免根据测试结果反复挑选模型。
    best_k = search.best_params_["kneighborsclassifier__n_neighbors"]
    print(f"最佳邻居数：{best_k}")
    print(f"测试准确率：{search.score(X_test, y_test):.2%}")


if __name__ == "__main__":
    main()
