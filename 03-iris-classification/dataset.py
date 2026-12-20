from sklearn.datasets import load_iris


def load_data():
    iris = load_iris(as_frame=True).frame
    iris.columns = [
        "sepal_length",
        "sepal_width",
        "petal_length",
        "petal_width",
        "target",
    ]
    return iris
