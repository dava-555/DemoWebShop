from selenium.webdriver.common.by import By

from models.user import User
from pages.base_page import BasePage


class RegistrationPage(BasePage):
    FIRST_NAME = (By.ID, "FirstName")
    LAST_NAME = (By.ID, "LastName")
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    CONFIRM = (By.ID, "ConfirmPassword")
    SUBMIT = (By.ID, "register-button")
    RESULT = (By.CSS_SELECTOR, ".registration-result-page .result")

    def register(self, user: User):
        self.open("/register")
        self.fill(self.FIRST_NAME, user.first_name)
        self.fill(self.LAST_NAME, user.last_name)
        self.fill(self.EMAIL, user.email)
        self.fill(self.PASSWORD, user.password)
        self.fill(self.CONFIRM, user.password)
        self.click(self.SUBMIT)

    def result_text(self):
        return self.find(self.RESULT).text
