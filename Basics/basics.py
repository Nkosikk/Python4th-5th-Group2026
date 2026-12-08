import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
time.sleep(2)

driver.maximize_window()
driver.get("https://ndosisimplifiedautomation.vercel.app/#overview")
time.sleep(2)
driver.find_element(By.XPATH, "//span[normalize-space()='Login']").click()
driver.find_element(By.XPATH, "//input[@id='login-email']").send_keys("mashabela96@gmail.com")
time.sleep(2)
driver.find_element(By.XPATH, "//input[@id='login-password']").send_keys("Test@1234")
driver.find_element(By.XPATH, "//button[@id='login-submit']").click()
time.sleep(2)


