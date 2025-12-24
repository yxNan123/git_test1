# # 在控制台输入n个数字，按照输入end结束，并在控制中按数字从小到大输出列表
# def input_num():
#     numbers = []
#     while True:
#         number = input("请输入数字(输入end结束)：")
#         if number == "end":
#             break
#         try:
#             number = int(number)
#             numbers.append(number)
#         except ValueError:
#             print("请输入数字")
#             # continue
#     numbers.sort()
#     print(numbers)

# def input_num():
#     numbers = []
#     while True:
#         number = input("请输入数字(输入end结束)：")
#         if number == "end":
#             break
#         if number.isdigit():
#             numbers.append(int(number))
#         else:
#             print("请输入数字")
#     numbers.sort()
#     print(numbers)
#
#
# input_num()

# print("----------打印了1~20之间的偶数-----------")
# for i in range(2, 20, 2):
#     print(i)
#
#     for _ in range(5):
#         # _依然是一个变量
#         print("Hello", _)


# 设计一个程序，有两个列表，分别保存用户名和密码，每次在控制台中输入用户名和密码，就保存到不同的列表中，
# 输入end，则将所有的用户各密码，一起打印，格式为：用户名: xxx，密码：yyy
# 如果用户名重复，则提示：用户名已存在，请重新输入

# usernames = []
# passwords = []
# def input_user():
#     while True:
#         username = input("请输入用户名：")
#         password = input("请输入密码：")
#         if username in usernames:
#             print("用户名已存在，请重新输入")
#             continue
#         if username == "end" or password == "end":
#             break
#         usernames.append(username)
#         passwords.append(password)
#     for username, password in zip(usernames, passwords):
#         print(f"用户名：{username}，密码：{password}")
#
# input_user()

#用字典实现
users = []
def input_user():
    while True:
        username = input("请输入用户名：")
        password = input("请输入密码：")
        if any(user["username"] == username for user in users):
            print("用户名已存在，请重新输入")
            continue
        if username == "end" or password == "end":
            break
        users_dict = {"username":username,"password":password}
        users.append(users_dict)
    print(users)

input_user()
        



#列表表达式(生成数字列表) 例子：计算十以内每个数的平方
# squares = [i**2 for i in range(10)]
# squares = [i**2 for i in range(10) if i % 2 == 0 ]
#
# # 列表表达式(转换字符串列表) 例子：将字符串列表中的每个字符串转换为大写
# words = ["hello", "world", "python"]
# upper_words = [word.upper() for word in words]
# print(upper_words)
#
#
# #调用函数的列表推导式
# def add(x):
#     print("x", x)
#     return x + 1
#
#
# a = [add(x) for x in range(10)]
# print("a", a)