import pytest
# #写一个函数使用参数化，判断两数相加之和是否符合预期
@pytest.mark.parametrize("add_num,total",[("3+5",8),("4+4",8)])
def test_case(add_num,total):
    print(type(add_num))
    print(type(total))
    assert eval(add_num) == total, "相加结果不符合预期"


@pytest.mark.parametrize("add_num",["4+4","3+5"])
@pytest.mark.parametrize("total",[7,8])
def test_case(add_num, total):
    assert eval(add_num) == total, "相加结果不符合预期"


# if __name__ == '__main__':
#     pytest.main(["-vs"])