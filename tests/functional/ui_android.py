import pytest
from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy

@pytest.fixture
def android_driver():
    """创建 
    Android 设备的 WebDriver fixture
    创建Android设备
    """
    desired_caps = {
        "platformName": "Android",
        "deviceName": "emulator-5554",  # 模拟器设备名
        "appPackage": "com.example.android.app",  # 被测 App 包名
        "appActivity": "com.example.android.app.MainActivity",  # 启动 Activity
        "automationName": "UiAutomator2",
    }
    driver = webdriver.Remote("http://localhost:4723/wd/hub", desired_caps)
    yield driver
    driver.quit()  # 测试结束后关闭驱动

def test_login_flow(android_driver):
    """测试 Android App 登录流程"""
    # 定位用户名输入框并输入
    username_input = android_driver.find_element(by=AppiumBy.ID, value="username_field")
    username_input.send_keys("test_user")
    # 定位密码输入框并输入
    password_input = android_driver.find_element(by=AppiumBy.ID, value="password_field")
    password_input.send_keys("test_pass")
    # 点击登录按钮
    login_button = android_driver.find_element(by=AppiumBy.ID, value="login_button")
    login_button.click()
    # 断言登录后跳转到首页（通过判断首页元素是否存在）
    home_title = android_driver.find_element(by=AppiumBy.ID, value="home_title")
    assert home_title.text == "首页"

@pytest.mark.parametrize("username,password,expected", [
    ("test_user", "test_pass", "首页"),
    ("wrong_user", "wrong_pass", "登录失败"),
])
def test_login_various(android_driver, username, password, expected):
    """测试不同账号密码组合的登录结果"""
    username_input = android_driver.find_element(by=AppiumBy.ID, value="username_field")
    username_input.send_keys(username)
    password_input = android_driver.find_element(by=AppiumBy.ID, value="password_field")
    password_input.send_keys(password)
    login_button = android_driver.find_element(by=AppiumBy.ID, value="login_button")
    login_button.click()
    result_element = android_driver.find_element(by=AppiumBy.ID, value="result_title")
    assert result_element.text == expected

if __name__ == '__main__':
	pytest.main()

