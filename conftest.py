from sys import executable

import pytest,os

from .utils.get_path import get_par_path
from .utils.log import conf
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

import allure
import sys

# 将当前目录（.）添加到 Python 的模块搜索路径中，确保项目内的自定义模块（如utils下的模块）能被正常导入
sys.path.append('.')
"""
整个测试会话只启动一次 Chrome 浏览器、自动记录日志、测试结束后自动关闭浏览器
"""
@allure.feature('打开浏览器')
@pytest.fixture(scope='session', autouse=True)
def init_driver(request):
    log = conf.logcon()
    log.info("setup_class")
    driver_path = os.path.join(get_par_path(), "driver/ChromeDriver/chromedriver.exe")
    service = Service(executable_path=driver_path)
    driver = webdriver.Chrome(service=service)

    def close_browser():
        driver.quit()

        request.addfinalizer(close_browser)
    return driver