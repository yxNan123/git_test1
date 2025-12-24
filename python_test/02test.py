# 编写一个程序，输入两个数字和一个运算符(+-*/)，根据不同的运算符来做相应运算
# 如果运算符不对，则打印提示，运算符错误，需要在控制台打印结果 x + y = 结果。例如 2 + 3 = 5
from operator import contains

# x= int(input("请输入数字："))
# y= int(input("请输入数字："))
# z= input("请输入运算符：")
#
# if z == "+":
#     print(f"{x} {z} {y}=", x + y)
# elif z == "-":
#     print(f"{x} {z} {y}=", x - y)
# elif z == "*":
#     print(f"{x} {z} {y}=",x * y)
# elif z == "/":
#     print(f"{x} {z} {y}=",x / y)
# else:
#     print("运算符错误")



#年龄大于等于60，就不需要买票；年龄在12- 59岁，成人票；年龄在4-11岁 ，儿童票；年龄0-3岁 ，不要买票
# while True:
#     try:
#         age = int(input("请输入年龄："))
#         if age >= 60:
#             print("不需要买票")
#         elif 59 >= age >= 12:
#             print("成人票")
#         elif 11 >= age >= 4:
#             print("儿童票")
#         elif 3 >= age >= 0:
#             print("不要买票")
#         else:
#             print("请输入正确的年龄")
#             continue
#         break
#     except ValueError:
#         print("请输入数字")



# 方案一，循环判断每个字符是否是纯数字
# while True:
#     x_str = input("请输入第一个数字：")
#     # 判断输入的每个一字符是否是纯数字
#     for c in x_str:
#         if c not in "0123456789":
#             print("输入的内容有错误，请重新输入")
#             break # break和continue只影响最接近的循环
#     # break # 跳出了while循环
#     else:
#         # 循环没有被break跳出，说明没有出现错误
#         break

# 方案二：使用python自带的isdigit 方法
while True:
    a = input("请输入数字：")
    if a.isdigit():
        print(a.isdigit())
        break
    else:
        print("输入内容有误，请输入数字")




