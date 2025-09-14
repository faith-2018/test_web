# 登录页元素及定位方式
from selenium.webdriver.common.by import By

class LoginPageLocators(object):
    # 登录用户名的元素定位，采用元组形式，通过id定位
    username_text = (By.NAME, "username")
    password_text = (By.NAME, "password")
    login_submit = (By.CSS_SELECTOR, ".orangehrm-login-button")
    join_name_text = (By.CSS_SELECTOR, "p.oxd-userdropdown-name")
