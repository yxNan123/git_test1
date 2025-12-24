import pytest
#当不想执行某测试用例时，跳过该用例，判定某条件不符合要求即跳过用例

a = 1
b = 2

@pytest.mark.skipif(condition= a<b,reason= "a<b条件不符合要求")
def test_skip():
    assert 1 == 2

@pytest.mark.skipif(condition= a>b,reason= "a>b条件不符合要求")
def test_skip2():
    assert 1 == 1

@pytest.mark.skip(reason= "直接跳过用例")
def test_skip3():
    assert 1 == 2

if __name__ == '__main__':
    pytest.main(["-vs"])