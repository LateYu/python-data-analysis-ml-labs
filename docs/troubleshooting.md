# 常见问题

[项目首页](../README.md) · [安装步骤](installation.md)

| 现象 | 处理方式 |
| --- | --- |
| 找不到 pandas 或 streamlit | 在仓库根目录激活虚拟环境，用 `python -m pip install -r requirements.txt` 安装依赖。|
| 电影分析缺少 clean_ratings.csv | 先运行 `python 02-movie-analysis/clean_data.py`。|
| 网页提示先训练或模型版本不兼容 | 在当前环境中重新运行对应的 `train.py`，刷新页面。只加载自己训练的模型。|
| Titanic 缺文件或缺少 Survived 列 | 按[数据说明](../05-titanic-prediction/README.md)使用带标签的 train.csv。|
| 端口已占用 | 在 Streamlit 启动命令末尾加 `--server.port 8510`，打开终端显示的地址。|
| 运行后没有弹出图表 | 图表直接保存到各项目的 `outputs/`，可用图片查看器打开。|
