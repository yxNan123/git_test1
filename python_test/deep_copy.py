
def t2():
    print("\n=== 深拷贝与浅拷贝示例 ===")
    # 深拷贝示例：使用循环+递归函数实现
    import copy

    # 定义一个递归深拷贝函数，递归函数就是自己调用自己
    def deep_copy(obj):
        # 基本数据类型直接返回
        if isinstance(obj, (int, float, str, bool, type(None))):
            return obj
        # 列表类型处理。isinstance(对象变量, 类型, 类型),判断对象是否是指定的类型，是返回True，不是返回False
        elif isinstance(obj, list):
            new_list = []
            for item in obj:
                # 对列表中每个元素递归调用深拷贝
                new_list.append(deep_copy(item))
            return new_list
        # 字典类型处理
        elif isinstance(obj, dict):
            new_dict = {}
            for key, value in obj.items():
                # 对字典的键值对递归调用深拷贝
                new_dict[deep_copy(key)] = deep_copy(value)
            return new_dict
        # 元组类型处理
        elif isinstance(obj, tuple):
            new_tuple = []
            for item in obj:
                # 对元组中每个元素递归调用深拷贝
                new_tuple.append(deep_copy(item))
            return tuple(new_tuple)
        # 其他类型直接返回
        else:
            return obj

    # 测试数据
    a = {
        "name": "张三",
        "age": 25,
        "hobbies": ["读书", "游泳", "编程"],
        "address": {
            "city": "北京",
            "district": "朝阳区"
        },
        "friends": [
            {"name": "李四", "age": 23},
            {"name": "王五", "age": 26}
        ]
    }

    print("创建原始数据a:")
    print(f"a 的ID: {id(a)}")
    print(f"a['hobbies'] 的ID: {id(a['hobbies'])}")
    print(f"a['address'] 的ID: {id(a['address'])}")
    print()

    # 使用自定义深拷贝函数
    b = deep_copy(a)
    # 浅拷贝示例：使用copy模块的copy函数实现
    c = copy.copy(a)  # 更明确地使用copy模块的copy函数

    # 验证深拷贝结果
    print("拷贝操作后:")
    print(f"原始数据a 的ID: {id(a)}")
    print(f"深拷贝数据b 的ID: {id(b)}")
    print(f"浅拷贝数据c 的ID: {id(c)}")
    print()

    print("内部对象的ID比较:")
    print(f"a['hobbies'] 的ID: {id(a['hobbies'])}")
    print(f"b['hobbies'] 的ID: {id(b['hobbies'])} (深拷贝，不同对象)")
    print(f"c['hobbies'] 的ID: {id(c['hobbies'])} (浅拷贝，相同对象)")
    print(f"a['hobbies'] is c['hobbies']: {a['hobbies'] is c['hobbies']} (浅拷贝指向同一对象)")
    print()

    print(f"a['address'] 的ID: {id(a['address'])}")
    print(f"b['address'] 的ID: {id(b['address'])} (深拷贝，不同对象)")
    print(f"c['address'] 的ID: {id(c['address'])} (浅拷贝，相同对象)")
    print(f"a['address'] is c['address']: {a['address'] is c['address']} (浅拷贝指向同一对象)")
    print()

    # 修改原始数据，验证深拷贝效果
    print("修改原始数据...")
    a["name"] = "张三丰"  # 修改基本数据类型
    a["hobbies"].append("旅游")  # 修改嵌套的列表
    a["address"]["city"] = "上海"  # 修改嵌套的字典

    print("\n修改原始数据后各拷贝的情况:")
    print("原始数据 a:", a)
    print("深拷贝数据 b:", b)
    print("浅拷贝数据 c:", c)
    print()
    print("可以看到:")
    print("- 深拷贝b完全不受影响")
    print("- 浅拷贝c中的列表和字典受到了影响，因为它们指向同一对象")


# 调用t2函数
t2()