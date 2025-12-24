#字典遍历健
# dict = {"name": "张三", "age": 18, "sex": "男"}
# for key in dict:
#     print(key)
#     print(dict[key])

#字典遍历值
# dict = {"name": "张三", "age": 18, "sex": "男"}
# vs = dict.values()
# print("my_dict.values()", vs, type(vs))
# list_vs = list(vs)
# print("list_vs", list_vs, type(list_vs))
# for value in  list_vs:
#     print(value)
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# dict = {"name": "张三", "age": 18, "sex": "男"}
# # print(dict.values())
# vs = dict.values()
# vs_list = list(vs)
# for i in vs_list:
#     print(i)
#---------- --------------------------
# for value in dict.values():
#     print(value)

#清除字典的所有键值对
# dict.clear()
# # print(dict)

#创建一个字典副本
# dict1 = dict
# print(dict)
# print(dict1 is dict)
# new_dict = dict.copy()
# print(new_dict, dict is new_dict)
# dict.clear()
# print(new_dict)
# print(dict)

#将一个字典中的键值对添加到另一个字典中，如果有相同的健，更新该健的值
# dict1 = {"name": "张三", "age": 18, "sex": "男"}
# dict2 = {"name": "李四", "address": "beijing", "sex": "男"}
# dict1.update(dict2)
# print(dict1)



# 字典遍历键值对
dict = {"name": "张三", "age": 18, "sex": "男"}
for key, value in dict.items():
    print(key, value)


#字典推导式
# #从一个列表创建字典，创建一个包含数字及其平方的字典
# numbers = [1, 2, 3, 4, 5]
# # numbers_dict = {i : i ** 2 for i in numbers}
# numbers_dict = {i:i**2 for i in numbers if i % 2 == 0}
# print(numbers_dict)
#
# #从两个列表创建字典
# names = ["张三", "李四", "王五"]
# ages = [18, 19, 20]
# users = {name: age for name,age in zip(names,ages)}
# print(users)
#
# # 将二维列表转换成字典，创建一个包含学生及成绩的字典
# students = [["张三", 18], ["李四", 19], ["王五", 20]]
# students_dict = {student[0]:student[1] for student in students}
# print(students_dict)
# print(id(students_dict))
#
# a = 10
# print(id(a),id(10))


# list_1 = [1, 2, 3]
# list_2 = list_1
# list_2.append(4)
# print(id(list_1), id(list_2))
#
# list_3 = list_1.copy()  # 创建新对象，list_3指向新地址
# list_3.append(5)
# print(list_1, list_3)
#
# list_4 = list_1[:]  # 创建新对象，list_3指向新地址
# list_4.append(6)
# print(id(list_1), id(list_2), id(list_3), id(list_4))


# 举例，字典列表的内存分析，二维列表或二维以上都是类似的
# dict_list_1有三个元素，每个元素都是一个字典
# 通过索引来获取值，比如，dict_list_1[0]，得到的是第一个字典的地址
# dict_list_1 = [
#     {"name": "张三", "age": 18, "hobby": ["打球", "看电影"]},
#     {"name": "李四", "age": 20, "hobby": ["打球", "看电影"]},
#     {"name": "王五", "age": 22, "hobby": ["打球", "看电影"]},
# ]
# # 修改值
# # 复制字典列表
# dict_list_2 = dict_list_1.copy() # 创建新对象，dict_list_2指向新地址
# # 是通过浅复制，所以dict_list_2里三个元素保存字典地址与dict_list_1里三个元素保存字典地址是一样
# dict_list_3 = dict_list_1 # dict_list_3和dict_list_1指向同一个地址
# 取出第一个进来修改
# first = dict_list_1[0]
# first["age"] = 19
# first["hobby"].append("写代码")
# print(dict_list_1 , dict_list_3) # 打印是否是一样
# print(dict_list_1, dict_list_2) # 打印是否是一样
# # # 可以通过id函数来查看内存地址
# print(id(first), id(dict_list_2[0]))
#
# 好好理解下面的情况
xingqu = ["打球", "看电影"]
# 三条数据中的hobby指向的是同一个地址
dict_list_4 = [
    {"name": "张三", "age": 18, "hobby": xingqu},
    {"name": "李四", "age": 20, "hobby": xingqu},
    {"name": "王五", "age": 22, "hobby": xingqu},
]
# 取出第一条
other = dict_list_4[0]
# 通过哪一条数据来修改都是一样的
other["hobby"].append("写代码")
print("dict_list_4", dict_list_4)