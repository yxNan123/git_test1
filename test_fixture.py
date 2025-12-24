import pytest

def test_case1():
    print("testcase1")

def test_case2():
    print("testcase2")

def test_case3(login):
    print("testcase3")

if __name__ == '__main__':
    pytest.main(["-vs"])