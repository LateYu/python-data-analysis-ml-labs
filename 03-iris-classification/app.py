from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# 在 PyCharm 终端执行：python -m streamlit run app.py
ROOT = Path(__file__).resolve().parent
st.title("鸢尾花分类系统")
path = ROOT / "outputs" / "knn.joblib"
if not path.exists():
    st.error("请先运行当前项目的 train.py")
    st.stop()
# 只加载本项目自己训练生成的模型文件
model = joblib.load(path)
cols = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
labels = ["山鸢尾", "变色鸢尾", "维吉尼亚鸢尾"]
values = [
    st.number_input(label, min_value=0.1, max_value=10.0, value=v, step=0.1)
    for label, v in zip(
        ["花萼长度", "花萼宽度", "花瓣长度", "花瓣宽度"], [5.1, 3.5, 1.4, 0.2]
    )
]
if st.button("开始预测"):
    sample = pd.DataFrame([values], columns=cols)
    st.success(labels[int(model.predict(sample)[0])])
    st.write("邻居投票比例（不是校准后的概率）")
    st.bar_chart(pd.Series(model.predict_proba(sample)[0], index=labels))
