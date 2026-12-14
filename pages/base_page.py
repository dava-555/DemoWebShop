from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    BASE_URL = "https://demowebshop.tricentis.com"
    LOG_OUT = (By.CSS_SELECTOR, "a.ico-logout")
    LOG_IN = (By.CSS_SELECTOR, "a.ico-login")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, path):
        self.driver.get(self.BASE_URL + path)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        field = self.find(locator)
        field.clear()
        field.send_keys(value)

    def logout(self):
        self.click(self.LOG_OUT)
        self.find(self.LOG_IN)

    def logout_is_visible(self):
        return self.find(self.LOG_OUT).is_displayed()
