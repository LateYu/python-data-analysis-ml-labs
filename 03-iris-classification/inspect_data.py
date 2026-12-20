"""查看鸢尾花的测量值，检查每类样本在训练集和测试集中的数量。"""

from dataset import SPECIES, load_data, split_data


def main():
    flowers = load_data()
    print("前五条记录（长度单位为厘米）：")
    print(flowers.head())

    # X 表示用来预测的四项测量值，y 表示已知的品种编号。
    X_train, X_test, y_train, y_test = split_data(flowers)
    print("训练集、测试集的行列数：", X_train.shape, X_test.shape)

    for number, name in enumerate(SPECIES):
        train_count = (y_train == number).sum()
        test_count = (y_test == number).sum()
        print(f"{number} {name}：训练 {train_count} 条，测试 {test_count} 条")


if __name__ == "__main__":
    main()
