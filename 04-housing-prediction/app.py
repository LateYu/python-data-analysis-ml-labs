from pathlib import Path

import joblib
import pandas as pd
import streamlit as st
from plotnine.data import txhousing

# 以脚本所在位置定位项目，不依赖 PyCharm 的工作目录。
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
st.set_page_config(page_title="机器学习实训", layout="centered")
st.title("城市月度房价中位数预测")
st.caption("历史教学模型，美元；不是单套房估价，也不用于当前投资决策。")
city = st.selectbox("城市", sorted(txhousing.city.unique()))
year = st.number_input("年份", 2000, 2015, 2014)
month = st.slider("月份", 1, 12, 6)
name = st.selectbox("模型", ["Linear", "Forest"])
if st.button("预测"):
    path = OUT / (name + ".joblib")
    if not path.exists():
        st.error("请先运行当前项目的 train.py")
    else:
        model = joblib.load(path)
        x = pd.DataFrame([{"year": year, "month": month, "city": city}])
        st.metric("预测中位数（美元）", f"{model.predict(x)[0]:,.0f}")
