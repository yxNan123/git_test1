import os
from datetime import datetime

# file = open("user_information.json","r",encoding = "UTF-8")
# # content = file.read()
# # content1 = file.readline()
# content3 = file.readlines()
# for line in content3:
#     print(line)
# print("file contents",content3)
# file.close()


# with open("user_information.json","r",encoding = "UTF-8") as file:
#     # file.read()
#     print("file contents",file.read())


# file = open("user_information.json","a+",encoding = "UTF-8")
# file.write(f"1111-{datetime.now()}")
# lines = ["line1\n","line2","line3\n"]
# file.writelines(lines)
# file.close()

# with open("user_information.json","r",encoding = "UTF-8") as file:
#     print("file contents",file.read())


# with open("user_information.json","w+",encoding = "UTF-8") as file:
#     file.write(f"111111-{datetime.now()}")
#     lines = ["line\n","line1\n","line2\n"]
#     file.writelines(lines)
    # print("file contents",file.read())
    # 由于文件指针在写入后位于文件末尾，直接read()可能无法读取到内容，需要先seek(0)重置指针位置。

# print("文件完整路径",__file__)
# print("当前命令所在的目录",os.getcwd())
# print("当前文件所在的目录",os.path.dirname(__file__))
# print("绝对路径",os.path.abspath("user_information.json.txt"))
# file_path = os.path.join(os.path.dirname(__file__),"user_information.json")
# file = open(file_path,"r+",encoding = "UTF-8")
# print("file contents",file.read())
# file.close()


with open(os.path.join(os.path.dirname(__file__),"user_information.json"),"r+",encoding = "UTF-8") as file:
    file.seek(0) #移动到文件开头
    position = file.tell() #获取当前指针位置
    print("当前指针位置",position)
    content = file.readline()
    print(content)
    file.seek(5)
    print(file.tell())
    print(file.readline())