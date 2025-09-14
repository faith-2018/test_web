from selenium.webdriver.support.wait import WebDriverWait

from test_web.pages.login_locators import LoginPageLocators
from test_web.pages.base_public_method import BasePage


class LoginPage(BasePage):
    # 1、输入用户名
    def enter_username(self, username):
        # 智能等待加载这个元素
        # 等待加载用户这个文本框
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.find_element(*LoginPageLocators.username_text))
        # 用户名元素定位，加“*”是将元组格式拆成两个参数
        element = self.driver.find_element(*LoginPageLocators.username_text)
        # 单击
        element.click()
        # 清空文本框
        element.clear()
        # 输入传入的内容
        element.send_keys(username)

    # 2、输入密码
    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.find_element(*LoginPageLocators.password_text))
        element = self.driver.find_element(*LoginPageLocators.password_text)
        element.click()
        element.send_keys(password)

    # 3、单击登录
    def click_login(self):
        element_clik = self.driver.find_element(*LoginPageLocators.login_submit)
        element_clik.click()

    # 4、返回要验证的文本，登录成功
    def result_login_success(self):
        WebDriverWait(self.driver, 15).until(
            lambda driver: driver.find_element(*LoginPageLocators.password_text))
        return self.driver.find_element(*LoginPageLocators.join_name_text).text