from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashBoardPage:
    label_welcome_xpath = "//*[@id='app-main-content']/section/div[1]/div[1]/h2/span[1]"


    def __init__(self, driver):
        self.driver = driver

    def verifyWelcomeMessageIsDisplayed(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located((By.XPATH, self.label_welcome_xpath)))
        element.is_displayed()
