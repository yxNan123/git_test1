import pytest
#测试因为某种原因就应该失败，来做一个标记

def test_case1():
    assert 1 == 1, "用例1失败"

@pytest.mark.xfail(reason= "标记这个用例为失败")
def test_case2():
    assert 1 == 1, "用例2失败"

def test_case3():
    assert 1 == 1, "用例3失败"

if __name__ == '__main__':
    pytest.main(["-vs"])