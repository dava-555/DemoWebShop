from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class BooksPage(BasePage):
    CARDS = (By.CSS_SELECTOR, ".product-item")
    TITLE = (By.CSS_SELECTOR, ".product-title a")
    ADD = (By.CSS_SELECTOR, ".product-box-add-to-cart-button")
    SUCCESS = (By.CSS_SELECTOR, "#bar-notification.success")

    def add_to_cart(self, name):
        self.open("/books")
        self.find(self.CARDS)
        for card in self.driver.find_elements(*self.CARDS):
            if card.find_element(*self.TITLE).text == name:
                card.find_element(*self.ADD).click()
                self.find(self.SUCCESS)
                return
        raise LookupError(f"Book not found: {name}")
