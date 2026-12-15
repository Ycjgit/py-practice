"""第一个 Python 练习脚本：变量、列表、循环、函数、字典。

运行方式（在项目目录下先激活虚拟环境）：
    Activate.ps1  →  位于 .venv/Scripts/ 下
    python hello.py
"""


def greet(name: str) -> str:
    """返回一句问候语。"""
    return f"你好，{name}！欢迎开始 Python 练习。"


def squares(n: int) -> list[int]:
    """返回 1 到 n 的平方。"""
    return [i ** 2 for i in range(1, n + 1)]


def average(numbers: list[float]) -> float:
    """求平均值，空列表返回 0。"""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def main() -> None:
    print(greet("杨程捷"))

    nums = squares(5)
    print("1-5 的平方:", nums)
    print("合计:", sum(nums))
    print("平均值:", average([88, 92, 79, 95]))

    # 字典：模拟一个"车辆测试记录"
    record = {
        "车型": "某型纯电轿车",
        "测试项目": "0-100km/h 加速",
        "结果_秒": 6.8,
        "是否合格": True,
    }
    for key, value in record.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    main()
