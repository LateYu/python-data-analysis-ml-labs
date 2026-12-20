"""选择城市、年月和模型，查看历史月度成交价中位数的预测结果。"""

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st
from plotnine.data import txhousing

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def main():
    st.set_page_config(page_title="机器学习实训", layout="centered")
    st.title("城市月度房价中位数预测")
    st.caption("历史教学模型，美元；不是单套房估价，也不用于当前投资决策。")

    cities = sorted(txhousing["city"].unique())
    city = st.selectbox("城市", cities)
    year = st.number_input("年份", min_value=2000, max_value=2015, value=2014)
    month = st.slider("月份", min_value=1, max_value=12, value=6)
    model_name = st.selectbox("模型", ["Linear", "Forest"])

    if not st.button("预测"):
        return

    # 训练脚本分别保存了两个模型，按下拉框的选择读取其中一个。
    model_path = OUTPUT_DIR / f"{model_name}.joblib"
    if not model_path.exists():
        st.error("请先运行当前项目的 train.py")
        return

    model = joblib.load(model_path)
    sample = pd.DataFrame([{"year": year, "month": month, "city": city}])
    predicted_price = model.predict(sample)[0]
    st.metric("预测中位数（美元）", f"{predicted_price:,.0f}")


if __name__ == "__main__":
    main()
