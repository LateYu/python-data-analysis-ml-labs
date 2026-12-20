"""用相同的历史数据训练两种回归模型，比较它们在后续年份的预测误差。"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from plotnine.data import txhousing
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
FEATURES = ["year", "month", "city"]


def split_by_year():
    """用 2014 年之前的数据训练，留出 2014 和 2015 年的数据做测试。"""
    housing = txhousing.dropna(subset=["median"])

    # 按时间先后划分，避免模型提前看到未来的房价。
    training = housing[housing["year"] < 2014]
    testing = housing[housing["year"] >= 2014]
    return training, testing


def build_model(regressor):
    """为每个回归模型配上相同的预处理步骤。"""
    # 年份和月份缺失时用训练集的中位数填补。城市名转换为一组 0/1 列。
    preprocessing = ColumnTransformer(
        [
            ("num", SimpleImputer(strategy="median"), ["year", "month"]),
            ("cat", OneHotEncoder(handle_unknown="ignore"), ["city"]),
        ]
    )

    # 训练和网页预测都执行相同的转换，网页可以直接传入城市名。
    return Pipeline(
        [
            ("prep", preprocessing),
            ("model", regressor),
        ]
    )


def calculate_metrics(name, actual, predicted):
    """MAE 和 RMSE 的单位都是美元。RMSE 对较大的误差更敏感。"""
    return {
        "model": name,
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": root_mean_squared_error(actual, predicted),
        "R2": r2_score(actual, predicted),
    }


def save_comparison_chart(actual, predictions):
    """把两个模型的结果画在同一张图上，方便比较。"""
    figure, axes = plt.subplots(figsize=(7, 5))
    for name, predicted in predictions.items():
        axes.scatter(actual, predicted, s=9, alpha=0.35, label=name)

    # 虚线上预测值等于实际值。点在虚线上方时，模型高估了房价。
    limits = [actual.min(), actual.max()]
    axes.plot(limits, limits, "k--")
    axes.set(xlabel="Actual USD", ylabel="Predicted USD", title="Held-out 2014–2015")
    axes.legend()
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "evaluation.png", dpi=150)
    plt.close(figure)


def main():
    plt.switch_backend("Agg")
    OUTPUT_DIR.mkdir(exist_ok=True)

    training, testing = split_by_year()
    print("训练集和测试集的记录数：", len(training), len(testing))

    regressors = {
        "Linear": LinearRegression(),
        "Forest": RandomForestRegressor(
            n_estimators=60, max_depth=12, random_state=42, n_jobs=1
        ),
    }

    # 两个模型使用同样的输入列和测试记录，才能直接比较误差。
    actual = testing["median"]
    predictions = {}
    results = []

    for name, regressor in regressors.items():
        model = build_model(regressor)
        model.fit(training[FEATURES], training["median"])

        predicted = model.predict(testing[FEATURES])
        predictions[name] = predicted
        results.append(calculate_metrics(name, actual, predicted))
        joblib.dump(model, OUTPUT_DIR / f"{name}.joblib")

    report = pd.DataFrame(results)
    print(report)
    report.to_csv(OUTPUT_DIR / "metrics.csv", index=False)
    save_comparison_chart(actual, predictions)


if __name__ == "__main__":
    main()
