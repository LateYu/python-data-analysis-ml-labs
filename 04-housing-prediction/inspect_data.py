"""查看得州各城市的月度交易记录，导出与预测有关的四列数据。"""

from pathlib import Path

from plotnine.data import txhousing

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def main():
    # 每行代表一个城市的一个月，median 是当月成交价中位数（美元）。
    print("原始数据的行列数：", txhousing.shape)
    print(txhousing.head())
    print("每列缺失值的数量：")
    print(txhousing.isna().sum())

    columns = ["year", "month", "city", "median"]
    housing = txhousing[columns]
    print(housing.describe(include="all"))

    # 没有真实成交价就无法计算预测误差。输入列的缺失值留到训练时处理。
    housing = housing.dropna(subset=["median"])
    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / "selected.csv"
    housing.to_csv(output_path, index=False)
    print("已保存：", output_path)


if __name__ == "__main__":
    main()
