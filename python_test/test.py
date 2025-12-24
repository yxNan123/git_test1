# 1,格式化字符串：
# - 输入一个名字 `name` 和一个年龄 `age`，使用格式化字符串输出 "My name is [name] and I am [age] years old."。
# - 示例输入：`name = "Alice"`, `age = 30`
# - 示例输出：`My name is Alice and I am 30 years old.`
import datetime
import time
from logging import exception


# def format_string(name, age):
#     """
#     格式化姓名和年龄信息为字符串
#
#     Args:
#         name: 姓名字符串
#         age: 年龄整数
#
#     Returns:
#         格式化后的字符串
#     """
#     return f"My name is {name} and I am {age} years old."
#
#
# print(format_string("box", 18))
#
# # 2、
# # 字符串拼接：
# # - 输入两个字符串 `str1` 和 `str2`，将它们拼接成一个新的字符串并输出。
# # - 示例输入：`str1 = "Hello"`, `str2 = "World"`
# # - 示例输出：`HelloWorld`
#
# def string_concatenation(str1, str2):
#     """
#       字符串拼接：
#       - 输入两个字符串 `str1` 和 `str2`，将它们拼接成一个新的字符串并输出。
#       - 示例输入：`str1 = "Hello"`, `str2 = "World"`
#       - 示例输出：`HelloWorld`
#
#       Args:
#           str1 (str): 字符串1
#           str2 (str): 字符串2
#
#       Returns:
#           str: 拼接后的字符串
#       """
#     if not isinstance(str1, str) or not isinstance(str2, str):
#         raise TypeError("输入必须是字符串")
#     return str1 + str2
#
# print(string_concatenation("fff","2"))
#

# 3简单计算器：
# - 输入两个浮点数 `num1` 和 `num2`，以及一个运算符 `operator`（`+`, `-`, `*`, `/`），计算并输出运算结果。如果运算符不是这四个之一，输出“无效运算符”。对于除法，如果除数为0，输出“除数不能为零”。
# - 示例输入：`num1 = 10`, `num2 = 3`, `operator = '*'`
# - 示例输出：`结果: 30.0`
#
# def calculator(num1, num2, operator):
#     if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
#         raise TypeError("操作数必须是数字类型")
#     if not isinstance(operator, str):
#         raise TypeError("运算符必须是字符串类型")
#     if operator == '+':
#         result = num1 + num2
#     elif operator == '-':
#         result = num1 - num2
#     elif operator == '*':
#         result = num1 * num2
#     elif operator == '/':
#         if num2 == 0:
#             raise ZeroDivisionError("除数不能为零")
#         result = num1 / num2
#     else:
#         raise ValueError("无效运算符")
#     return f"结果: {result}"
#
#
# print(calculator(6, 2, "/"))
#
#
# # 4、
# # 简单if判断：
# # - 输入一个整数 `num`，判断它是正数、负数还是零，并输出相应的结果。
# # - 示例输入：`num = -5`
# # - 示例输出：`负数`
#
#
# def check_number(num):
#     """
#     检查数字的正负性
#     Args:
#         num: 要检查的数字（整数或浮点数）
#     Returns:
#         str: "正数"、"负数"或"零"
#     Raises:
#         TypeError: 当输入不是数字类型时
#     """
#     if not isinstance(num, int):
#         raise TypeError("输入必须是整数")
#     if num > 0:
#         return "正数"
#     elif num < 0:
#         return "负数"
#     else:
#         return "零"
#
# print(check_number(5))
#
# # 5、
# # 列表元素反转：
# # - 创建一个包含任意元素的列表，使用`while`循环将该列表的元素顺序反转，并输出反转后的列表。
# # - 示例输入列表：`['a', 'b', 'c', 'd']`
# # - 示例输出：`['d', 'c', 'b', 'a']`
#
# def reverse_list(list1):
#     """
#     列表元素反转
#     Args：
#         list1：需要反转的列表
#     Returns:
#         list2:反转完成的列表
#     """
#     list2 = []
#     length = len(list1)
#     while length > 0:
#         list_value = list1[length - 1]
#         list2.append(list_value)
#         length -= 1
#     return list2
#
#
# print(reverse_list(['a', 'b', 'c', 'd']))



# 6、
# 对列表进行操作：
# 1.创建一个包含以下元素的列表，并打印其内容: `'apple', 'banana', 'cherry'`
# 2.打印出上题中列表的第二个元素。
# 3.在上题的列表末尾添加一个元素 `'orange'` 并打印修改后的列表。
# 4.删除上题中列表的最后一个元素并打印修改后的列表。
#
# create_list = ['apple', 'banana', 'cherry']
# print("打印初始列表",create_list)
# print("第二个元素",create_list[1])
# create_list.append('orange')
# print("添加orange后的列表",create_list)
# create_list.pop()
# print("删除后的列表",create_list)

# 7、
# 列表元素查找：
# - 创建一个包含若干整数的列表。使用`while`循环查找列表中是否存在某个特定的值，如果存在，则输出其索引；如果不存在，则输出一个提示信息。
# - 示例输入列表：`[10, 20, 30, 40, 50]`- 要查找的值：`30`
# - 示例输出：`2`（因为30在索引2处）

# def find_element(my_list ,find_value):
#     if my_list is None or not isinstance(my_list, list):
#         return "请输入列表"
#     length = len(my_list)
#     while length > 0:
#         value = my_list[length - 1]
#         if value == find_value:
#             return length - 1
#         else:
#             length -= 1
#     return "该值不存在"
#
#
# print(find_element([10, 20, 30, 40, 50], 3))

# 8、
# 列表切片：
# - 给定一个包含数字的列表，使用切片操作获取该列表的第1个到第3个元素（索引从0开始）。
# - 示例输入列表：`[10, 20, 30, 40, 50]`
# - 示例输出：`[20, 30, 40]`

# def get_since(num):
#     """
#     使用切片操作获取该列表的第1个到第3个元素
#     :param num:传入的列表
#     :return:返回的列表
#     """
#     if not isinstance(num, list):
#         return "请输入列表"
#     return num[1:4]
#
# print(get_since([10, 20, 30, 40, 50]))



# 字典推导式：
# - 使用字典推导式创建一个新的字典，其键和值分别基于给定列表的元素及其索引。
# - 示例输入列表：`（'a', 'b', 'c'）
# - 示例输出字典（键为索引，值为列表元素）：`{0: 'a', 1: 'b', 2: 'c'}`

# def new_dict(my_list):
#     if not isinstance(my_list, list):
#         raise ValueError("请输入列表")
#     new_dict = {i : my_list[i] for i in range(len(my_list))}
#     return new_dict
#
#
# print(new_dict(['a', 'b', 'c']))



# 10、
# 嵌套元组：
# - 创建一个包含嵌套元组的元组，并访问嵌套元组中的元素。
# - 示例输入嵌套元组：`nested_tuple = ((1, 2), (3, 4), (5, 6))`- 访问嵌套元组中的第一个元素：`(1, 2)`
# - 访问嵌套元组中第二个元组的第二个元素：`4`


# def get_list_value(my_tuple,outer_index,inner_index = None):
#     if outer_index < len(my_tuple):
#         if inner_index is not None:
#             if inner_index < len(my_tuple[outer_index]):
#                 return my_tuple[outer_index][inner_index]
#             else:
#                 raise IndexError("inner_index out of range")
#         else:
#             return my_tuple[outer_index]
#     raise IndexError("outer_index out of range")
#
# nested_tuple = ((1, 2), (3, 4), (5, 6))
# print(get_list_value(nested_tuple,2))



# 11、
# 遍历列表：
# - 使用`for`循环遍历一个列表，并打印出每个元素。
# - 示例输入列表：`my_list = [1, 2, 3, 4, 5]`
# - 示例输出：`1 2 3 4 5`（每个数字换行或空格分隔）

# def traverse_list(my_list):
#     for item in my_list:
#         print(item, end=" ")
#
# traverse_list([1, 2, 3, 4, 5])

# 12、
# 带有默认参数的函数
# 定义一个函数`add`，它接受两个整数作为参数，并返回它们的和。如果第二个参数没有提供，则默认值为10。调用这个函数并打印几种不同情况下的结果。
# **示例**：


# def add(a, b=10):
#     return a + b
#
# print(add(5))
# print(add(7, 4))


# 13、
# 定义与调用函数：
# - 定义一个简单的函数，接受两个参数并返回它们的和。
# - 示例定义：`def add(a, b): return a + b`
# - 调用函数并打印结果：`print(add(3, 5))`

# def add(a, b):
#     return a + b
#
#
# print(add(3, 5))


# 14、
# 装饰器debug_decorator
# **题目5**：
# 编写一个装饰器 `debug_decorator`，它接受一个函数作为参数，并在调用该函数之前和之后打印一条调试信息，包括函数的名称和它的参数。
# **示例**

#
# def debug_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("被装饰函数名称：",func.__name__)
#         result = func(*args, **kwargs)
#         print("被装饰函数参数：", args, kwargs)
#         return result
#
#     return  wrapper
#
# @debug_decorator
# def add(a, b):
#     # print(a + b)
#     return a + b
#
#
# add(1, 2)

# 15、
# 装饰器**timer_decorator：
# 编写一个装饰器 `timer_decorator`，它接受一个函数作为参数，并测量该函数执行的时间（以秒为单位），然后打印出执行时间。
# **示例**：

def timer_decorator(func):
    def wrapper():
        start_time = time.time()
        func()
        end_time = time.time()
        execution_time = end_time - start_time
        print(f"执行时间：{execution_time}秒")

    return  wrapper

@timer_decorator
def my_function():
    time.sleep(2)



my_function()


# **创建文件一个可以写入的txt文件**：

# def crate_file(file_name, content = ""):
#     with open(file_name, "a") as f:
#         f.write(content)
#     print(f"文件{file_name}创建成功")
# crate_file("test.txt", "hello world")
# crate_file("test.txt","jjj")



# **类对象定义与属性访问考核
# 定义一个名为`Animal`的类，该类具有两个公有属性：`name`和`legs`。
# 同时，定义一个私有属性`_sound`，该属性在初始化时设置。编写一个方法`make_sound`，
# 该方法打印出动物的叫声，使用私有属性`_sound`。

# class Animal:
#     name = ""
#     legs = 0
#
#     def __init__(self, sound):
#         self._sound = sound
#
#     def make_sound(self):
#         print(self._sound)
#
#
# animal = Animal("喵喵喵")
# animal.make_sound()



# **类方法考核**
# 定义一个类`Person`，该类具有实例属性`name`和`age`。
# 编写一个类方法`from_birth_year`，该方法接受一个名字和一个出生年份作为参数，
# 并返回一个`Person`对象，其`age`属性根据当前年份和出生年份计算得出（你可以使用`datetime`模块来获取当前年份）。

# class Person:
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     @classmethod
#     def from_birth_year(cls, name, birth_year):
#         now_year = datetime.datetime.now().year
#         age = now_year - birth_year
#         return cls(name, age)
#
# person = Person.from_birth_year("张三", 1990)
# print(f"name:{person.name},age:{person.age}")


# **异常处理考核**
# 编写一个函数`divide`，该函数接受两个参数`a`和`b`，并返回它们的商。
# 如果`b`为零，则捕获`ZeroDivisionError`异常，并返回一个字符串"Error: Division by zero"。


# def divide(a, b):
#     try:
#         return a/b
#     except ZeroDivisionError:
#         return "Error"
#
#
# print(divide(1, 4))


# 21、
# 二分查找算法考核**
# 编写一个函数`binary_search(arr, target)`，该函数接受一个已排序的数组`arr`和一个目标值`target`，并返回目标值在数组中的索引。
# 如果目标值不在数组中，则返回-1。
#
# def binary_search(arr, target):
#     for i in range(len(arr)):
#         if arr[i] == target:
#             return i
#     return -1
#
#
# print(binary_search([3, 4, 3, "fsfs", 5, 6, 1, 8, 9, 10], 10))


# 22、
# 类对象定义与实例化考核**
# 定义一个名为`Person`的类，该类具有两个实例属性：`name`和`age`。
# 编写一个初始化方法`__init__`来设置这些属性，并编写一个方法`introduce`，
# 该方法打印出这个人的自我介绍，格式为：“Hello, my name is [name] and I am [age] years old.”

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
