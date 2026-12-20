from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

# 以脚本所在位置定位项目，不依赖 PyCharm 的工作目录。
ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
st.set_page_config(page_title="机器学习实训", layout="centered")
st.title("泰坦尼克号历史生存分类演示")
st.caption("仅用于历史数据教学，不是现实安全或个人风险预测工具。")
pclass = st.selectbox("舱位等级", [1, 2, 3])
sex = st.selectbox("性别", ["female", "male"])
age = st.number_input("年龄", 0.0, 80.0, 25.0)
fare = st.number_input("票价", 0.0, 520.0, 30.0)
sib = st.slider("兄弟姐妹/配偶数", 0, 8, 0)
par = st.slider("父母/子女数", 0, 6, 0)
if st.button("预测"):
    path = OUT / "tree.joblib"
    if not path.exists():
        st.error("请先运行当前项目的 train.py")
    else:
        model = joblib.load(path)
        x = pd.DataFrame(
            [
                {
                    "Pclass": pclass,
                    "Sex": sex,
                    "Age": age,
                    "Fare": fare,
                    "SibSp": sib,
                    "Parch": par,
                }
            ]
        )
        st.write("预测类别：", "生存" if model.predict(x)[0] == 1 else "未生存")
        st.write("模型估计生存概率：", f"{model.predict_proba(x)[0, 1]:.1%}")
