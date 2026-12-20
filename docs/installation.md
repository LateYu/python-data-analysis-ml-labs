# 本地环境

[项目首页](../README.md) · [常见问题](troubleshooting.md)

使用 Python 3.11。在仓库根目录创建独立环境，按系统选择一组命令。

### macOS / Linux

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

新开终端时重新激活环境。用 `python -m pip check` 检查依赖，再按项目说明运行。训练、预测应使用同一个解释器。用 Ctrl+C 停止网页服务，用 `deactivate` 退出环境。
