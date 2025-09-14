from datetime import datetime
import pytest,os

from test_web.pages.login_method import LoginPage
from test_web.pages.base_public_method import BasePage
from test_web.utils.get_path import get_par_path
from test_web.utils.log import conf
from test_web.utils.read_yaml import get_yaml_data
from selenium import webdriver
import allure

# 提取到类外部（推荐，更符合Pytest fixture的设计习惯）
@pytest.fixture(scope="class")
def login_data():
    yaml_path = os.path.join(get_par_path(), 'config/config.yaml')
    test_data = get_yaml_data(yaml_path)
    return test_data

class TestClass(object):
    log = conf.logcon()  # 若需要日志，直接创建log对象，而非通过self
    log.info("read conf.yaml")
    @allure.feature("登录成功")
    @allure.step("使用管理员身份登录")
    def test_login(self, init_driver, login_data):
        self.log.info("login")
        init_driver.get(login_data['baseURL']+"/web/index.php/auth/login")
        init_driver.maximize_window()
        init_driver.implicitly_wait(30)
        base_page = BasePage(init_driver)

        # 初始化登录页（去掉while）
        allure.step("初始化登录页")
        login_page = LoginPage(init_driver)

        # 输入用户名密码并登录（去掉while）
        allure.step("输入用户名及密码后单击登录")
        login_page.enter_username(login_data['username'])
        login_page.enter_password(login_data['password'])
        login_page.click_login()

        # 断言登录成功（修正预期值）
        allure.step("断言admin是否登录成功")
        assert "f xq" == login_page.result_login_success().strip()
        print("断言成功：用户名文本与预期一致！")
