#可变位置参数，用于在函数定义时接收任意数量的位置参数，这些参数会被收到一个元组中，在函数内部会想一个普通元组一一样处理他们
# from tkinter.font import names

#
# def print_arges(*args):
#     for arge in args:
#         print(args)
#
#
# # print_arges(1,2,3,4,5)
# # print_arges("hello", "world", "python")
# # print_arges()
#
# #可变位置参数还可以和普通位置参数一起使用，函数定义时，普通位置参数必须放在可变位置参数的前面，并且函数调用时必须先传普通位置参数的值
# def print_arges1(name, *args, age):
#     print("参数arges的类型：", type(args))
#     for arge in args:
#         print(arge)
#
#
# print_arges1("hh", 1,2,3,4,5, age=18)
# print_arges1("hh", age=18)
#
#

#可变关键字参数，用于在函数定义时接收任意数量的关键字参数，这些参数会被收到一个字典中，在函数内部会想一个普通字典一样处理他们
# def print_kwargs(**kwargs):
#     print("参数kwargs的类型：", type(kwargs))
#     for key, value in kwargs.items():
#         print(f"{key}={value}")
#
#
# print_kwargs(name="hh", age=18)
# print_kwargs(name="hh")
# print_kwargs()


# def print_mixed_kwargs(a, *args, **kwargs):
#     """
#     这是一个测试函数\n
#     a:任意值
#     """
#     print(f"第一个参数是: {a}")
#     for arg in args:
#         print(arg)
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
#
#
# print_mixed_kwargs(10, 20, 30, name='Alice', age=30)


# print("global_variable", global_variable) # 违反了先定义后使用原则
# 全局变量，在声明之后都可以使用，但不能在声明之前使用
# global_variable = "我是全局变量"
#
#
# def function_test():
#     # 局部变量，在函数内部声明，只能在函数内部使用
#     local_variable = "我是局部变量"
#     print(local_variable)
#     print(global_variable)
#     if True:
#         b = "局部变量"  # 执行后b变量会被保存在函数作用域中
#
#     print(b)
#
#     # 将函数中的数据返回出去，给调用者访问
#     return (local_variable, b)
#
#
# # 调用test_function函数
# aa, bb = function_test()
# print("aa, bb", aa, bb)
# #
# # 在函数外部尝试访问局部变量，会报错
# # print(local_variable)
#
# # 在函数外部可以访问全局变量
# print("global_variable", global_variable)
#
# # 块级作用域，在Python块级作用域不是很去限制，只要代码执行就会添加数据
# # 添加到内存，然后在全局作用域也可以使用
# if True:  # 只是加个条件
#     # 在if语句块中声明的变量，只能在if语句块中访问
#     a = "我是if语句块中的变量"  # a变量会被放到全局作用域中
#     print("a1", a)
#
# print("a2", a)


# x = 10  # 全局变量
#
# def func():
#     # SyntaxError: name 'x' is used prior to global declaration
#     global x  # 声明的全局变量，不能在global之前使用，一般写在最前面
#     print("x1", x)
#     x = 20    # 修改全局变量
#
# func()
# print(x)  # 输出 20（全局变量已被修改）


# 定义一个lambda函数，用于计算两个数的和
# 调用匿名函数# 格式：函数名 = lambda 参数1, 参数2, ... : 函数体
# 函数体中只能有一行代码，且是表达式，表达式就是会有返回值语句，例如，1，1+2，a+b，print()不是表达式
# 定义一个匿名函数，用于计算两个数的和
#
# sum1 = lambda x, y: x + y
# result = sum1(1, 2)
# print(result)

# 写一个过滤列表元素的功能# 将偶数取出来，保存到一个新的列表中
# list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# new_list = filter(lambda x: x % 2 == 0, list1)
# print(new_list)
# print(type(new_list))
# print(list(new_list))
# print(type(list(new_list)))


#回调函数，一个函数可以作为参数传递给另一个函数，这个被传递的函数，就是回调函数
#定义一个回调函数
# def callback_name(name):
#     print("hello", name)


#接受回调函数作为参数的函数
# def main_function(username, callback):
#     print(type(callback))
#     callback(username)  #触发回调
#
#
# main_function("alice", callback_name)

# #使用回调函数定义排序规则
# data = [
#     {"name": "alice", "age": 18},
#     {"name": "bob", "age": 20},
#     {"name": "charlie", "age": 16},
#     {"name": "david", "age": 19},
# ]
#
#
# #按年龄排序的回调
# def sort_by_age(item):
#     return item["age"]
#
#
# sort_date = sorted(data, key=sort_by_age)
#
# print(sort_date)


#过滤偶数
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# new_numbers = list(filter(lambda x: x % 2 == 0, numbers))


x = 10  # 全局变量

def func():
    # SyntaxError: name 'x' is used prior to global declaration
    global x # 声明的全局变量，不能在global之前使用，一般写在最前面
    print("x1", x)
    x = 20    # 修改全局变量

func()
print(x)