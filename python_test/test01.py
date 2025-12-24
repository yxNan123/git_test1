# #"完成一个简易计算器功能，实现几个数字的相加"
#
# def input_user_num():
#     while True:
#         try:
#             input_num = int(input("要实现相加的数字个数是："))
#             if input_num <= 0:
#                 print("请输入大于0的数字")
#                 continue
#             break
#         except ValueError:
#             print("请输入整数")
#     add_number = []
#     for i in range(input_num):
#         while True:
#             try:
#                 numbers = float(input("请输入想要相加的数字："))
#                 add_number.append(numbers)
#                 break
#             except ValueError:
#                 print("请输入有效数字")
#     return add_number
#
# def add(add_number):
#     add_number_sum = sum(add_number)
#     if add_number_sum.is_integer():
#         result = int(add_number_sum)
#     else:
#         result= add_number_sum
#     # add_number_sum= 0
#     # for i in add_number:
#     #     add_number_sum += i
#     print(f"计算结果是：{result}")
#
#
# if __name__ == '__main__':
#     add(input_user_num())




#"完成一个简易计算器功能，实现几个数字的相加"

def input_user_num():
    while True:
        input_num_str = input("要实现相加的数字个数是：")
        if input_num_str.isdigit() and int(input_num_str) > 0:
            input_num = int(input_num_str)
            break
        else:
            print("请输入大于0的数字")
    add_number = []
    for i in range(input_num):
        while True:
            try:
                numbers = float(input("请输入想要相加的数字："))
                add_number.append(numbers)
                break
            except ValueError:
                print("请输入有效数字")
    return add_number

def add(add_number):
    add_number_sum = sum(add_number)
    if add_number_sum.is_integer():
        result = int(add_number_sum)
    else:
        result= add_number_sum
    # add_number_sum= 0
    # for i in add_number:
    #     add_number_sum += i
    print(f"计算结果是：{result}")


if __name__ == '__main__':
    add(input_user_num())

