# py-practice

Python 练习项目。用 Python 3.13.17（安装位置 `E:\Python313`），依赖装在项目自带的虚拟环境里，不污染全局。

## 第一次使用

```powershell
cd E:\GitProjects\py-practice
.\.venv\Scripts\Activate.ps1
python hello.py
```

命令行前面出现 `(.venv)` 就说明虚拟环境已激活；输入 `deactivate` 退出。

> 如果提示"禁止运行脚本"，执行一次：
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## 常用命令

```powershell
python hello.py                      # 运行脚本
python                               # 进入交互式环境，exit() 退出
python -m pip install 包名            # 装库
python -m pip install -r requirements.txt   # 按清单装
python -m pip list                   # 看已装了什么
```

国内下载慢就加镜像：`-i https://pypi.tuna.tsinghua.edu.cn/simple`

## 项目结构

```
py-practice/
├── .venv/            # 虚拟环境（已被 git 忽略，不进仓库）
├── .gitignore        # 排除垃圾文件和密钥
├── hello.py          # 第一个练习脚本
├── requirements.txt  # 依赖清单
└── README.md
```

## 已知约定

- 项目目录全用英文/数字命名，避免中文路径带来的编码问题。
- 换电脑时不要拷贝 `.venv`，重新 `python -m venv .venv` 再按 requirements.txt 装一次即可。
