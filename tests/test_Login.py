import time

import allure
import pytest

from Pages.homePage import HomePage
from Pages.loginPage import LoginPage
from utils.config_userInput_properties import ReadConfigUserInput


class Test_Login:
    url = ReadConfigUserInput().getURL()
    email = ReadConfigUserInput().getEmail()
    password = ReadConfigUserInput().getPassword()

    @pytest.mark.Nkosi
    @allure.severity(allure.severity_level.CRITICAL)
    def test_loginToNdosiWebsite1(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.hp = HomePage(self.driver)
        self.lp = LoginPage(self.driver)
        self.hp.clickLoginButton()
        self.lp.enterEmail(self.email)
        self.lp.enterPassword(self.password)
        self.lp.clickLoginSubmitButton()


        time.sleep(2)
        self.driver.quit()