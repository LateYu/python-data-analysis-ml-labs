from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
from plotnine.data import txhousing
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

# 以脚本所在位置定位项目，不依赖 PyCharm 的工作目录。
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

plt.switch_backend("Agg")
# 数据为城市每月房价中位数（美元），不是单套房屋价格。
df = txhousing.copy().dropna(subset=["median"])
features = ["year", "month", "city"]
# 按时间划分：用过去预测未来，避免随机混入未来数据。
train = df[df.year < 2014]
test = df[df.year >= 2014]
X_train = train[features]
y_train = train["median"]
X_test = test[features]
y_test = test["median"]
# 数值列填补中位数；城市为文字，转换为独热编码。
prep = ColumnTransformer(
    [
        ("num", SimpleImputer(strategy="median"), ["year", "month"]),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["city"]),
    ]
)
# Pipeline 将预处理和模型绑在一起，fit 只接触训练集。
models = {
    "Linear": LinearRegression(),
    "Forest": RandomForestRegressor(
        n_estimators=60, max_depth=12, random_state=42, n_jobs=1
    ),
}
rows = []
fig, ax = plt.subplots(figsize=(7, 5))
for name, estimator in models.items():
    model = Pipeline([("prep", prep), ("model", estimator)])
    model.fit(X_train, y_train)  # 学习训练数据中的规律
    pred = model.predict(X_test)  # 对未见过的时间段预测
    rows.append(
        {
            "model": name,
            "MAE": mean_absolute_error(y_test, pred),
            "RMSE": mean_squared_error(y_test, pred) ** 0.5,
            "R2": r2_score(y_test, pred),
        }
    )
    ax.scatter(y_test, pred, s=9, alpha=0.35, label=name)
    joblib.dump(model, OUT / (name + ".joblib"))
lo, hi = y_test.min(), y_test.max()
ax.plot([lo, hi], [lo, hi], "k--")
ax.set(xlabel="Actual USD", ylabel="Predicted USD", title="Held-out 2014–2015")
ax.legend()
fig.tight_layout()
fig.savefig(OUT / "evaluation.png", dpi=150)
report = pd.DataFrame(rows)
report.to_csv(OUT / "metrics.csv", index=False)
print("训练/测试：", len(train), len(test))
print(report)
