# 创建一个类名为Student，拥有两个实例属性age和name，还有一个类属性school、其中age和name可以通过构造方法赋值
# ● 定义一个实例方法introduce打印学生信息
# ● 定义一个类方法来修改school属性
# ● 定义一个静态方法来判断年龄是否大于等于 18 岁


class Student:
    school = '八中'

    def __init__(self,age,name):
        self.age = age
        self.name = name

    @classmethod
    def modify_school(cls,new_school):
        cls.school = new_school

    def introduce(self):
        print('我叫%s,今年%d岁,我来自%s'%(self.name,self.age,Student.school))

    @staticmethod
    def is_adult(age):
        return age >= 18


student= Student(14,'小王')
Student.modify_school('上海大学')
student.introduce()
print(Student.is_adult(student.age))