# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     # def __str__(self):
#     #     return f"Person(name={self.name}, age={self.age})"
#
#     def __repr__(self):
#         return f"Person('{self.name}', {self.age})"
#
#
# person = Person("Alice", 30)
# print(str(person))  # 输出: Person(name=Alice, age=30)
# # print(repr(person))  # 输出: Person('Alice', 30)
# print(person)



class Shape:
    def __init__(self, color, name="shape"):
        self.color = color
        self.name = name
        self.c = "Shape"

    def display_color(self):
        print(f"The shape is {self.color}.")

    def t1(self):
        print("Shape t1")

    # def area(self):
    #     pass


# 方形类
class Square(Shape):
    def __init__(self, name, color, side_length):
        super().__init__(color, name)  # 调用父类的构造函数
        self.side_length = side_length # Square独有的属性
        # 有同名属性c，会覆盖父类的属性
        self.c = "Square"

    def area(self):
        return self.side_length ** 2

    def t1(self):
        print("Square t1", self.c)
        # 调用父类的方法
        super().t1()


# 圆形类
class Circle(Shape):
    def __init__(self, name, color, radius):
        super().__init__(color, name)  # 调用父类的构造函数
        self.radius = radius # Circle独有的属性

    def area(self):
        return 3.14 * self.radius ** 2

    def t1(self):
        print("Circle t1", self.c)

# 定义一个三角形类
class Triangle(Shape):
    def __init__(self, name, color, base, height):
        super().__init__(color, name)
        self.base = base
        self.height = height


# square = Square(color="red", side_length=10, name="正方形")
# square.display_color()
# print(square.area())
# square.t1()
circle = Circle(color="blue", radius=5, name="圆形")
print(circle.area())
circle.t1()