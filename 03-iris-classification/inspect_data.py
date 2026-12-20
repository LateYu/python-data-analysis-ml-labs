from pathlib import Path

from dataset import load_data
from sklearn.model_selection import train_test_split

# 路径以当前文件为基准，不依赖 PyCharm 工作目录
ROOT = Path(__file__).resolve().parent
# 读取真实鸢尾花数据，四列测量值的单位都是厘米
df = load_data()
# X 是输入特征，y 是正确答案（0、1、2）
X = df.iloc[:, :4]
y = df["target"]
# 80% 用于训练，20% 用于最终测试；分层保证各类比例一致
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# 查看数据，检查每类数量和划分结果
print(df.head())
print(y.value_counts())
print("训练集、测试集：", X_train.shape, X_test.shape)
