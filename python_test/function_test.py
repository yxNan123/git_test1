# 设计一个ATM系统的程序，支持注册、登录、取款和存款功能。程序启动后，在控制台提示："欢迎使用华测 ATM，请输入需要进行的操作，例如，注册、登录、退出"
# ● 注册：
#   ○ 输入注册后，进入注册操作
#   ○ 输入用户名，用户名不能重复注册，否则提示用户名重复，用户不能为空
#   ○ 输入密码，密码长度大于 3，否则提示密码长度至少三位
#   ○ 成功注册后，提示注册成功，余额默认为 0。
#   ○ 支持注册多个用户
# ● 登录：
#   ○ 用户通过输入用户名和密码进行登录。
#   ○ 输入用户名，用户名不能为空
#   ○ 输入密码，密码长度大于 3，否则提示密码长度至少三位
#   ○ 登录成功后，显示用户余额和操作菜单（取款，存款，转账）；
#   ○ 登录失败，给出相应错误提示，如 “用户名不存在” 或 “密码错误” 。
# ● 退出：输入退出，则退出程序
# 登录成功后的功能
# ● 存款：
#   ○ 输入存款后，进入存款操作
#   ○ 输入存款金额，金额必须为大于 0 的数值。
#   ○ 存款成功后，显示用户余额和操作菜单（取款，存款，转账、退出登录）
# ● 取款：
#   ○ 输入取款后，进入取款操作。
#   ○ 输入取款金额，取款金额不能大于存款金额，否则给出提示，重新输入取款
#   ○ 取款成功后，显示用户余额和操作菜单（取款，存款，转账、退出登录）
# ● 转账：
#   ○ 输入转账后，进入转账操作。
#   ○ 输入收款人用户名，用户名输入后判断是否存在，如果不存在提示，XXX 该用户名不存在，请重新输入，
#   ○ 请输入转账金额，大于等于 0 小于等于余额，否则，提示金额错误，请重新输入
#   ○ 转账成功后，显示用户余额和操作菜单（取款，存款，转账、退出登录）
# ● 退出登录
#   ○ 在控制台提示："欢迎使用华测 ATM，请输入需要进行的操作，例如，注册、登录、退出"
"""
文件json数据格式设计
{
“users”：{
    "username1":{
        "password":"user_password1",
        "balance":0
    }
    "username2":{
        "password":"user_password2",
        "balance":0
    }
}
}
"""
import json
import os

DATA_FILE = "user_information.json"

#初始化用户数据字典
users = {}

#加载用户数据
def load_users():
    global users
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE,"r",encoding = "UTF-8") as file:
                user_data = json.load(file)
                users = user_data.get("users",{})
        except Exception as e:
            print("数据文件读取错误",e)
            users = {}

#保存用户数据
def save_users():
    try:
        with open(DATA_FILE, "w", encoding="UTF-8") as f:
            json.dump({"users": users}, f, ensure_ascii=False, indent=4)
    except Exception as e:
        print("用户数据保存错误", e)

#用户输入
def user_input(prompt):
     while True:
        str_input = input(f"请输入{prompt}：")
        if not str_input:
            print(f"{prompt}不能为空,请重新输入")
        else:
            return str_input

#用户进入程序操作菜单
def user_start():
    while True:
        start = input("欢迎使用 ATM，请输入需要进行的操作，注册、登录、退出:")
        if start == "注册":
            register()
        elif start == "登录":
            login()
        elif start == "退出":
            print("退出程序")
            exit()
        else:
            print("输入有误，请重新输入")

#用户注册
def register():
   while True:
        while True:
            user_name = user_input("用户名")
            if user_name in users:
                print("用户名已存在,请重新输入")
                continue
            break
        while True:
            password = user_input("密码")
            if len(password) < 3:
                print("密码长度必须大于等于3位，请重新输入")
                continue
            break
        users[user_name] = {
            "password":password,
            "balance":0
        }
        print("注册成功")
        save_users()
        answer = input("是否继续注册？请回答是/否：")
        if answer != "是":
            break

#用户登录
def login():
    while True:
        user_name = user_input("用户名")
        while True:
            password = user_input("密码")
            if len(password) < 3:
                print("密码长度必须大于等于3位，请重新输入")
                continue
            break
        if user_name in users:
            if users[user_name]["password"] == password:
                print("登录成功，您的余额为，",users[user_name]["balance"])
                user_option(user_name)
            else:
                print("密码错误，请重新输入")
        else:
            print("用户不存在，请重新输入")


#用户登录后操作菜单
def user_option(current_user):
     while True:
        option = input("欢迎使用 ATM，请输入需要进行的操作，取款、存款、转账、退出:")
        if option == "取款":
            withdraw_money(current_user)
        elif option == "存款":
            deposit_money(current_user)
        elif option == "转账":
            transfer_money(current_user)
        elif option == "退出":
            print("欢迎下次光临")
            exit()
        else:
            print("请输入正确的操作")

# 取款：
def withdraw_money(current_user):
    while True:
        amount_str = user_input("取款金额")
        if not amount_str.isdigit():
            print("请输入整数数字")
            continue
        amount = int(amount_str)
        if amount > users[current_user]["balance"]:
            print("取款金额不能大于余额,请重新输入取数")
            continue
        else:
            users[current_user]["balance"] -= amount
            print(f"取款成功，余额为：{users[current_user]["balance"]}")
        save_users()
        user_option(current_user)

# 存款：
def deposit_money(current_user):
    while True:
        amount_str = user_input("存款金额")
        if amount_str.isdigit():
            amount = int(amount_str)
            users[current_user]["balance"] += amount
            save_users()
            print(f"存款成功，当前余额为：{users[current_user]['balance']}")
            user_option(current_user)
        else:
            print("存款金额需为大于零数字，请输入正确的金额")
            continue

# 转账：
def transfer_money(current_user):
    while True:
        recipient = user_input("收款人用户名")
        if recipient == current_user:
            print("不能给自己转账,请重新输入")
            continue
        elif recipient not in users:
            print("该用户不存在，请重新输入")
            continue
        else:
            while True:
                amount_str = user_input("转账金额")
                if amount_str.isdigit():
                    amount = int(amount_str)
                    if amount > users[current_user]["balance"]:
                        print("余额不足,请重新输入转账金额")
                        continue
                    else:
                        users[current_user]["balance"] -= amount
                        users[recipient]["balance"] += amount
                        save_users()
                        print(f"{current_user}给{recipient}转账成功,当前余额为{users[current_user]['balance']}")
                        user_option(current_user)
                else:
                    print("请输入大于零数字，请重新输入")
                    continue

if __name__ == "__main__":
    load_users()
    user_start()





