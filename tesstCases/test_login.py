import pytest
from selenium import webdriver
import time
from PageObjects.PageLoginObjects import LoginPage


class TestLogin:
    def test_login(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        self.driver.maximize_window()
        self.lp = LoginPage(self.driver)
        self.lp.usernameSetup("Admin")
        self.lp.passwordSetup("admin123")
        self.lp.clickButton()
        time.sleep(3)
        self.driver.close()