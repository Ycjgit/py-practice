# 第 2 课：if 判断 —— 让程序会做选择
# 运行方式：python lesson2.py

print("========== 1. 比较运算：结果是 True 或 False ==========")
print(65 > 60)      # True   大于
print(65 < 60)      # False  小于
print(65 >= 65)     # True   大于或等于
print(65 == 65)     # True   等于（注意是两个等号！）
print(65 != 60)     # True   不等于

print()
print("========== 2. 最简单的 if ==========")
temperature = 42
if temperature > 40:
    print("温度过高，立即停止测试")      # 这行缩进了，说明它属于 if 管
print("这一行没缩进，不管温度多少都会执行")

print()
print("========== 3. if / else：两条路选一条 ==========")
score = 78
if score >= 60:
    print("及格了")
else:
    print("不及格，需要补考")

print()
print("========== 4. if / elif / else：多条路挑一条 ==========")
# 注意：条件是从上往下判断，一旦某条成立，后面的全部跳过

print("--- 温度判断 ---")
temp = 25
if temp >= 40:
    print("危险，停机")
elif temp >= 30:
    print("偏高，关注")
elif temp >= 0:
    print("正常")
else:
    print("低温，需预热")

print()
print("========== 5. 实战：BMI 自动判断 ==========")
height = float(input("请输入身高（米，例如 1.65）："))
weight = float(input("请输入体重（公斤，例如 65）："))

bmi = weight / height ** 2

if bmi < 18.5:
    level = "偏瘦"
elif bmi < 24:
    level = "正常"
elif bmi < 28:
    level = "偏胖"
else:
    level = "肥胖"

print(f"你的 BMI = {bmi:.2f}，属于：{level}")

print()
print("========== 6. 用 and / or 把条件串起来 ==========")
# and 表示"并且"，两个都满足才算真；or 表示"或者"，满足一个就算真
battery_temp = 35
battery_soc = 12        # 电量百分比

if battery_temp > 45 or battery_soc < 15:
    print("报警：温度过高或电量过低，请检查")
else:
    print("各项参数正常")

print()
print("========== 小练习（你来写）==========")
# 需求：根据 score 输出等级
#   90 分及以上 -> 优秀
#   80-89      -> 良好
#   60-79      -> 及格
#   60 以下    -> 不及格
# 提示：照抄第 5 段的结构，把 bmi 换成 score，把 18.5 / 24 / 28 换成 90 / 80 / 60
score = 78
if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 60:
    print("及格")
else:
    print("不及格")


soc = 55
if soc > 80:
    print("电量充足")
elif soc >= 20:
    print("电量一般")
else:
    print("需要充电")