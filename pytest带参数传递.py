import pytest

@pytest.mark.parametrize("login",["admin","test"], indirect=True)
def test_login(login):
    user_login = login
    print(f"登录成功了, {user_login}")
    assert user_login != ""

if __name__ == '__main__':
    pytest.main(["-vs"])