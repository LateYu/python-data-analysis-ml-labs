"""查看乘客样本和缺失值，导出用于分析的七列数据。"""

from pathlib import Path

from passenger_data import load_passengers

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def main():
    passengers = load_passengers()
    print("记录数和列数：", passengers.shape)
    print(passengers.head())

    # 每个空单元格对应一个 True。按列求和就能看出哪些字段需要填补。
    print("各列缺失值数量：")
    print(passengers.isna().sum())

    columns = ["Pclass", "Sex", "Age", "Fare", "SibSp", "Parch", "Survived"]
    selected = passengers[columns]
    print(selected.describe(include="all"))

    # 没有生存结果的行不能用于监督学习。年龄等输入列留到训练时填补。
    selected = selected.dropna(subset=["Survived"])
    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / "selected.csv"
    selected.to_csv(output_path, index=False)
    print("已保存：", output_path)


if __name__ == "__main__":
    main()
