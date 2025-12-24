#写一个装饰器来计算函数执行时间
import time


def time_decorator(func):
    def wrapper_function(*args, **kwargs):
        start_time = time.time()
        r = func(*args, **kwargs)
        end_time = time.time()
        used_time = end_time - start_time
        # print("函数执行时间：", used_time)
        print(f"{func.__name__}的执行时间是{used_time}秒")
        return used_time
    return wrapper_function



#计算该函数执行时间
@time_decorator
def add(a, b):
    return a + b


add(1,2)