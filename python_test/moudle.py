# #os模块用于与操作系统进行交互，提供了许多操作系统相关的功能，比如文件和目录操作、获取系统信息等。
# import os
#
# #获取当前文件所在的工作目录
# print("__file__",__file__)
# #打印当前命令所在的目录
# print(os.getcwd())
# print(os.path.dirname(__file__))
# #创建一个新目录
# # if not os.path.exists("new_dir"):
# #     os.mkdir("new_dir")
# #     print("new_dir创建成功")
# #列出当前目录下所有文件及文件夹
# print(os.listdir())
# print(os.listdir("."))
# #删除刚才创建的目录（该目录需要为空）
# if os.path.exists("new_dir"):
#     os.rmdir("new_dir")
# else:
#     print("new_dir不存在")
import random
import time
from datetime import datetime

#
# import math
#
# # 计算圆的面积，半径为5
# radius = 5
# area = math.pi * radius ** 2
# # area = math.pi * math.pow(radius, 2)
# print("圆的面积：", area)
#
# # 向上取整
# print("向上取整：", math.ceil(3.15))
# # 向下取整
# print("向下取整：", math.floor(3.15))
# # 四舍五入
# print("四舍五入：", round(3.15), round(3.5))

# import random
#
# # 生成一个0到1之间的随机浮点数
# random_float = random.random()
# print("随机浮点数：", random_float)
#
# # 一个随机整数 N，满足 a <= N <= b
# random_int = random.randint(1, 100)
# print("随机整数：", random_int)
#
# my_list = [1, 2, 3, 4, 5]
# random.shuffle(my_list)
# print("打乱后的列表：", my_list)
#
# random_item = random.choice(my_list)
# print("随机选择的元素：", random_item)
#
# random_char = random.choice("hello")
# print("随机字符：", random_char)

# 练习：实现一个由数字组成的4 个字验证码功能，例如：0247, 1328, 1429, 1529,
# def generate_verification_code():
#     verification_code = random.randint(1000, 9999)
#     return verification_code
#
#
# print("验证码",generate_verification_code())
# def generate_verification_code():
#     verification_code = ""
#     for i in range(4):
#         num = random.randint(0, 9)
#         verification_code = verification_code + str(num)
#     return verification_code
# print("验证码",generate_verification_code())



from datetime import datetime, timedelta

# 获取当前日期和时间
now = datetime.now()
print("当前日期和时间：", now)

# 创建一个指定日期和时间的对象
specific_date = datetime(2024, 12, 31, 23, 59, 59)
print("指定日期和时间：", specific_date)
d1 = datetime.fromisoformat("2024-12-31T23:59:59")
print("d1", d1)
d2 = datetime.strptime("2024年12月31日 23时59分59秒", "%Y年%m月%d日 %H时%M分%S秒")
print("d2", d2)

# 计算两个日期时间之间的时间间隔
time_difference = specific_date - now
print("时间间隔：", time_difference)

# 将时间间隔转换为秒
seconds = time_difference.total_seconds()
print("时间间隔（秒）：", seconds)
# abs取绝对值
print("time_difference.days", time_difference.days, abs(time_difference.days))

# 在当前时间基础上增加1小时
new_time = now + timedelta(hours=1)
print("增加1小时后的时间：", new_time)
a = timedelta(hours=1, minutes=1, seconds=1, milliseconds=1, microseconds=1, days=1, weeks=1)
print("a", a)

