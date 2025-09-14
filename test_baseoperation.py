from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


# 1. 配置 ChromeDriver 路径（替换为实际路径）
service = Service(executable_path="I:/soft/ChromeDriver/chromedriver.exe")
driver = webdriver.Chrome(service=service)

try:
    # 2. 访问登录页
    driver.get("http://192.168.31.200/orangehrm-5.7/web/index.php/auth/login")

    # 3. 显式等待：用户名输入框「可见」后输入
    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))  # 若name不是username，替换为实际属性（如By.ID, "txtUsername"）
    )
    username.send_keys("admin")
    time.sleep(2)

    # 4. 密码输入
    driver.find_element(By.NAME, "password").send_keys("8876098FXQq@@")

    # 5. 登录按钮「可点击」后点击
    driver.find_element(By.CSS_SELECTOR, ".orangehrm-login-button").click()

    # 6. 显式等待：用户名称元素「可见」后断言文本
    user_name = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "p.oxd-userdropdown-name"))
    )
    assert "f xq" == user_name.text.strip()  # strip()去除前后空格，避免断言失败
    print("断言成功：用户名文本与预期一致！")

except Exception as e:
    print(f"测试失败：{e}")
finally:
    # 7. 无论是否报错，都关闭浏览器释放资源
    time.sleep(5)
    driver.quit()