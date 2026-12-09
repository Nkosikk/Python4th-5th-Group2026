import time

import allure
import pytest

from Pages.homePage import HomePage
from utils.config_userInput_properties import ReadConfigUserInput


class Test_Login:
    url = ReadConfigUserInput().getURL()

    @pytest.mark.Nkosi
    @allure.severity(allure.severity_level.CRITICAL)
    def test_loginToNdosiWebsite1(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.hp = HomePage(self.driver)
        self.hp.clickLoginButton()
        time.sleep(2)
        self.driver.quit()