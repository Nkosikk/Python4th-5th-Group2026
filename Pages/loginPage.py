from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    textbox_email_id = "login-email"

    def __init__(self, driver):
        self.driver = driver

    def enterEmail(self, email):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located((By.ID, self.textbox_email_id)))
        element.clear()
        element.send_keys(email)
