from selenium.webdriver.common.by import By


class LoginPage:
    text_username_xpath = "//input[@placeholder='Username']"
    text_password_xpath = "//input[@placeholder='Password']"
    button_login_xpath = "//button[normalize-space()='Login']"

    def __init__(self, driver):
        self.driver = driver

    def usernameSetup(self, uname):
        username = self.driver.find_element(By.XPATH, self.text_username_xpath)
        username.clear()
        username.send_keys(uname)

    def passwordSetup(self, pwd):
        password = self.driver.find_element(By.XPATH, self.text_password_xpath)
        password.clear()
        password.send_keys(pwd)

    def clickButton(self):
        self.driver.find_element(By.XPATH, self.button_login_xpath).click()