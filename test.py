
import pytest

# def setup_module():
#     print("模块级别的前置处理")
#
# def teardown_module():
#     print("模块级别的后置处理")
#
# def setup_function():
#     print("函数级别的前置处理")
#
# def teardown_function():
#     print("函数级别的后置处理")
#
# def test_case1():
#     print("用例1")
#     assert 1 == 1
#
# def test_case2():
#     print("用例2")
#     assert 1 == 1

class TestDemo:
    @classmethod
    def setup_class(cls):
        print("类级别的前置处理")

    @classmethod
    def teardown_class(cls):
        print("类级别的后置处理")

    def setup_method(self):
        print("方法级别前置处理")

    def teardown_method(self):
        print("方法级别后置处理")

    def test_case2(self):
        print("用例2")
        assert 1 == 1

    def test_case1(self):
        print("用例1")
        assert 1 == 1

if __name__ == '__main__':
    pytest.main()