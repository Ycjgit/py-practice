# 第 1 课：打印、变量、运算、输入
# 运行方式：python lesson1.py
# 每一行前面的数字只是注释，不用敲

# ---------- 1. 打印：把东西显示到屏幕上 ----------
print("Hello, Python")          # 字符串要加引号
print(123)                      # 数字不用
print("我", "爱", "写代码")      # 逗号隔开，会空一格

# ---------- 2. 变量：给数据起个名字 ----------
name = "杨程捷"                  # 字符串 str
age = 29                        # 整数 int
height = 1.75                   # 小数 float
is_learning = True              # 布尔 bool，只有 True / False

print(name, age, height, is_learning)

# ---------- 3. 运算 ----------
print(10 + 3)     # 13   加
print(10 - 3)     # 7    减
print(10 * 3)     # 30   乘
print(10 / 3)     # 3.333...  除法，结果一定是小数
print(10 // 3)    # 3    整除，只要整数部分
print(10 % 3)     # 1    取余数
print(2 ** 10)    # 1024 乘方

# ---------- 4. f-string：把变量塞进句子里 ----------
print(f"我叫{name}，今年{age}岁，身高{height}米")

# ---------- 5. 输入：让程序问你问题 ----------
your_name = input("请输入你的名字：")
birth_year = input("请输入你的出生年份：")

# input 拿到的永远是文字，要算数必须先用 int() 转成整数
age_now = 2026 - int(birth_year)

print(f"{your_name}，你今年 {age_now} 岁")

# ---------- 小练习：把下面三行取消注释（删掉行首的 #），改一改再跑 ----------
a = 15
b = 4
print(f"{a} 除以 {b} 的商是 {a // b}，余数是 {a % b}")

height = 1.65
weight = 65
print(f"BMI = {weight / height ** 2:.2f}")
