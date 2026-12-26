from pages.books_page import BooksPage
from pages.cart_page import CartPage


class TestCart:
    def test_add_to_cart(self, driver, book):
        BooksPage(driver).add_to_cart(book)
        cart = CartPage(driver)
        cart.open_cart()
        assert book in cart.product_names()

    def test_remove_from_cart(self, cart_with_book, book):
        before = cart_with_book.product_names()
        cart_with_book.remove_product(book)
        after = cart_with_book.product_names()
        assert book not in after
        assert len(after) == len(before) - 1
