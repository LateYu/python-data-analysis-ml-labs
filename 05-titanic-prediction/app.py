"""输入乘客信息，查看决策树对这条历史样例的分类。"""

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

MODEL_PATH = Path(__file__).resolve().parent / "outputs" / "tree.joblib"


def read_passenger():
    """把网页输入整理成一行数据，列名与训练时保持一致。"""
    cabin_class = st.selectbox("舱位等级", [1, 2, 3])
    sex = st.selectbox("性别", ["female", "male"])
    age = st.number_input("年龄", min_value=0.0, max_value=80.0, value=25.0)
    fare = st.number_input("票价", min_value=0.0, max_value=520.0, value=30.0)

    siblings_or_spouse = st.slider("兄弟姐妹/配偶数", 0, 8, 0)
    parents_or_children = st.slider("父母/子女数", 0, 6, 0)

    passenger = {
        "Pclass": cabin_class,
        "Sex": sex,
        "Age": age,
        "Fare": fare,
        "SibSp": siblings_or_spouse,
        "Parch": parents_or_children,
    }
    return pd.DataFrame([passenger])


def main():
    st.set_page_config(page_title="机器学习实训", layout="centered")
    st.title("泰坦尼克号历史生存分类演示")
    st.caption("仅用于历史数据教学，不是现实安全或个人风险预测工具。")

    passenger = read_passenger()
    if not st.button("预测"):
        return

    if not MODEL_PATH.exists():
        st.error("请先运行当前项目的 train.py")
        return

    model = joblib.load(MODEL_PATH)
    prediction = model.predict(passenger)[0]
    result = "生存" if prediction == 1 else "未生存"

    # 第一行对应当前乘客，第二列对应类别 1（生存）。
    # 这个比例来自落在同一个叶节点的训练样本。
    survival_probability = model.predict_proba(passenger)[0, 1]
    st.write("预测类别：", result)
    st.write("模型估计生存概率：", f"{survival_probability:.1%}")


if __name__ == "__main__":
    main()
