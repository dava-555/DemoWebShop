from selenium.webdriver.common.by import By

from models.user import User
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    SUBMIT = (By.CSS_SELECTOR, ".login-button")

    def login(self, user: User):
        self.open("/login")
        self.fill(self.EMAIL, user.email)
        self.fill(self.PASSWORD, user.password)
        self.click(self.SUBMIT)
