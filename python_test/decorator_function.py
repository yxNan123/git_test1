#装饰器函数
# def decorator_function(func):   #func是被装饰的函数
#     print("这是装饰器函数")
#     def inner_function():
#         print("函数执行前")
#         func()
#         print("函数执行后")
#     return inner_function
#
#
#
# #使用装饰器
# @decorator_function
# def function():
#      print("被装饰的函数")
#
#
# function()



#装饰器的参数传递
# def decorator_function(func):
#     def wrapper_function(*args, **kwargs):
#         print("计算执行前")
#         r = func(*args, **kwargs)
#         print("计算结果为：", r)
#         print("计算执行后")
#         return r
#
#     return wrapper_function
#
#
#
#
# @decorator_function
# def add(a,b):
#     return a+b
#
# # r= add(1,2)
# # print(r)
#
# print( add(1,2))



#多装饰器


def decoration1(func):
    def wrapper_function(*args, **kwargs):
        print("装饰器1执行前")
        func()
        print("装饰器1执行后")
    return wrapper_function

def decoration2(func):
    def wrapper_function(*args, **kwargs):
        print("装饰器2执行前")
        func()
        print("装饰器2执行后")
    return wrapper_function


@decoration1
@decoration2
def function():
    print("这是被装饰的函数")

function()