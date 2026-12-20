"""在网页输入一朵花的四项测量值，观察最近三个邻居的投票结果。"""

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st
from dataset import FEATURES

MODEL_PATH = Path(__file__).resolve().parent / "outputs" / "knn.joblib"
FLOWER_NAMES = ["山鸢尾", "变色鸢尾", "维吉尼亚鸢尾"]


def read_measurements():
    """按训练时的列顺序读取四个输入框，单位为厘米。"""
    fields = [
        ("花萼长度", 5.1),
        ("花萼宽度", 3.5),
        ("花瓣长度", 1.4),
        ("花瓣宽度", 0.2),
    ]

    measurements = []
    for label, default in fields:
        value = st.number_input(
            label, min_value=0.1, max_value=10.0, value=default, step=0.1
        )
        measurements.append(value)

    return pd.DataFrame([measurements], columns=FEATURES)


def main():
    st.title("鸢尾花分类系统")
    if not MODEL_PATH.exists():
        st.error("请先运行当前项目的 train.py")
        return

    sample = read_measurements()
    if st.button("开始预测"):
        model = joblib.load(MODEL_PATH)
        species_id = model.predict(sample)[0]
        st.success(FLOWER_NAMES[species_id])

        # 例如三个邻居里有两个属于同一品种，该品种的投票比例就是 2/3。
        votes = model.predict_proba(sample)[0]
        st.write("邻居投票比例（不是校准后的概率）")
        st.bar_chart(pd.Series(votes, index=FLOWER_NAMES))


if __name__ == "__main__":
    main()
