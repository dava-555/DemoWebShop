import pytest

from pages.books_page import BooksPage
from pages.cart_page import CartPage

BOOK = "Computing and Internet"


def test_add_to_cart(driver):
    BooksPage(driver).add_to_cart(BOOK)
    cart = CartPage(driver)
    cart.open_cart()
    assert BOOK in cart.product_names()


@pytest.fixture
def cart_with_book(driver):
    BooksPage(driver).add_to_cart(BOOK)
    cart = CartPage(driver)
    cart.open_cart()
    assert BOOK in cart.product_names(), "Precondition failed: book missing"
    return cart


def test_remove_from_cart(cart_with_book):
    cart_with_book.remove_product(BOOK)
    assert BOOK not in cart_with_book.product_names()
