from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    textbox_email_id = "login-email"
    textbox_password_id = "login-password"
    button_submit_id = "login-submit"

    def __init__(self, driver):
        self.driver = driver

    def enterEmail(self, email):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located((By.ID, self.textbox_email_id)))
        element.clear()
        element.send_keys(email)

    def enterPassword(self, password):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located((By.ID, self.textbox_password_id)))
        element.clear()
        element.send_keys(password)

    def clickLoginSubmitButton(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located((By.ID, self.button_submit_id)))
        element.click()