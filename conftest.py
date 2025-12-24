import pytest

# @pytest.fixture(scope="module")
# def login():
#     print("登录")
#     yield
#     print("清理销毁数据")


# @pytest.fixture(autouse= True)
# def login():
#     print("登录")
#     yield
#     print("清理销毁数据")


# @pytest.fixture(autouse= True)
# def login(request):
#     user = request.param
#     print(f"登录的用户是, {user}")
#     return  user

#pytest配置函数
def pytest_configure(config):
    config_list= ["login","pay"] #标签名集合
    for item in config_list:
        config.addinivalue_line("markers", item)#将每个标签注册为pytest的标记




