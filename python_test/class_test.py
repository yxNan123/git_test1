
# class Person:
#     # 类属性
#     name = "张三"
#     age = 18
#     # city = "上海"
#
#     #定义初始化方法，然后python就不会提供默认的无参初始化方法了
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def info(self):
#         print(f"{self.name}{self.age}")
#
#     def walk(self):
#         print(f"{self.name}{self.age}正在走")
#
#     @classmethod
#     def run(cls):
#         cls.city = "北京"
#         print(f"{cls.city}{cls.name}{cls.age}正在跑")
#
# class Car:
#
#     color = "蓝色"
#     price = 5000
#     brand = "BMW"
#
#     def info(self):
#         print(f"{self.brand}{self.color}{self.price}")
#
#     def run(self):
#         print(f"{self.brand}{self.color}{self.price}正在运动")
#
# # Person.run()
# p = Person("hh",1)
# Person.city = "北京"
# print(p.city)


# person = Person("hh",19)
# person.info()
# person.walk()
# print(person.name)
# print(Person.name)
#
#
# car = Car()
# car.info()
# car.run()
# print(car.brand)
# print(Car.brand)


# class Circle:
#     pi = 3.14159
#
#     def __init__(self,radius):
#         self.radius = radius
#
#     def area(self):
#         return self.pi * (self.radius ** 2)
#

# circle = Circle(5)
# print(circle.area())
# print(Circle.area(circle))
# print(Circle.pi)

#
# class Myclass:
#     class_value = 20
#
#     @classmethod
#     def class_1(cls):
#         return cls.class_value
#     @classmethod
#     def class_2(cls):
#         return cls.class_1()
#
# # print(Myclass.class_2())
#
#
#
# class Mathutils:
#     c = 10
#
#     @staticmethod
#     def add(a,b):
#         print(Mathutils.c)
#         return a+b
#
# #
# print(Mathutils.add(10, 20))
# mathutils = Mathutils()
# print(mathutils.add(10, 20))


class Myclass:
    def __init__(self):
        self.__private_method()
        self._protected_method()

    def _protected_method(self):
        print("protected_method")

    def __private_method(self):
        print("private_method")

obj = Myclass()
obj._protected_method()
obj._Myclass__private_method()
