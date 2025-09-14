# 把所有页面公共方法写在这里

class BasePage(object):
    # 初始化是在类加载时加载的方法，在浏览器打开的基础上初始化浏览器参数
    # 初始化打开浏览器
    def __init__(self, driver):
        self.driver = driver

    # 截图
    def save_picture(self, filepath):
        self.driver.save_screenshot(filepath)