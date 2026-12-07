from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    button_login_xpath = "//span[text()='Login']"

    def __init__(self, driver):
        self.driver = driver

    def clickLoginButton(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_all_elements_located((By.XPATH, self.button_login_xpath)))
        element.click()