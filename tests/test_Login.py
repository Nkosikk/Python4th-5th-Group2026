import time

import allure
import pytest

from Pages.dashboardPage import DashBoardPage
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
        allure.attach(self.driver.get_screenshot_as_png(), name="home page", attachment_type=allure.attachment_type.PNG)
        self.hp = HomePage(self.driver)
        self.lp = LoginPage(self.driver)
        self.lp = LoginPage(self.driver)
        self.dp = DashBoardPage(self.driver)
        self.hp.clickLoginButton()
        self.lp.enterEmail(self.email)
        self.lp.enterPassword(self.password)
        allure.attach(self.driver.get_screenshot_as_png(), name="Login Screen", attachment_type=allure.attachment_type.PNG)
        self.lp.clickLoginSubmitButton()
        self.dp.verifyWelcomeMessageIsDisplayed()
        allure.attach(self.driver.get_screenshot_as_png(), name="Login Success", attachment_type=allure.attachment_type.PNG)


        time.sleep(2)
        self.driver.quit()