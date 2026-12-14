from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    CONTENT = (By.CSS_SELECTOR, ".order-summary-content")
    NAMES = (By.CSS_SELECTOR, ".cart a.product-name")
    ROWS = (By.CSS_SELECTOR, ".cart tr.cart-item-row")
    NAME = (By.CSS_SELECTOR, "a.product-name")
    REMOVE = (By.NAME, "removefromcart")
    UPDATE = (By.NAME, "updatecart")

    def open_cart(self):
        self.open("/cart")
        self.find(self.CONTENT)

    def product_names(self):
        self.find(self.CONTENT)
        return [link.text for link in self.driver.find_elements(*self.NAMES)]

    def remove_product(self, name):
        for row in self.driver.find_elements(*self.ROWS):
            if row.find_element(*self.NAME).text == name:
                row.find_element(*self.REMOVE).click()
                self.click(self.UPDATE)
                self.wait.until(EC.staleness_of(row))
                self.find(self.CONTENT)
                return
        raise LookupError(f"Product missing from cart: {name}")
