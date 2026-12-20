"""读取模拟成绩表，导出数学成绩达到 60 分的学生名单。"""

from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = PROJECT_DIR / "outputs"


def main():
    # 用脚本所在的目录找文件，从仓库根目录运行也能找到成绩表。
    scores = pd.read_excel(PROJECT_DIR / "data" / "scores.xlsx")

    print(scores.head())
    print("行列数：", scores.shape)
    print("列名：", scores.columns.tolist())
    print("数据类型：", scores.dtypes)
    print(scores[["姓名", "数学"]].head())

    # 每一行都会得到一个 True 或 False。只保留条件为 True 的行。
    passed_math = scores["数学"] >= 60
    passing_students = scores[passed_math]
    print("数学及格人数：", len(passing_students))

    OUTPUT_DIR.mkdir(exist_ok=True)
    passing_students.to_excel(OUTPUT_DIR / "数学及格名单.xlsx", index=False)


if __name__ == "__main__":
    main()
