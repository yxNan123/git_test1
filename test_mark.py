import pytest

@pytest.mark.login
def test_a():
    print("login")

@pytest.mark.pay
def test_b():
    print("pay")

@pytest.mark.login
def test_c():
    print("login")

if __name__ == '__main__':
    pytest.main()