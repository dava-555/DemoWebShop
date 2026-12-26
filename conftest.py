import logging
import re
from datetime import datetime
from uuid import uuid4

import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from models.user import User
from pages.books_page import BooksPage
from pages.cart_page import CartPage
from pages.registration_page import RegistrationPage
from utils.logger_config import ROOT, configure_logger
from utils.selenium_listener import SeleniumEventListener

logger = logging.getLogger("shop.tests")
DRIVER = pytest.StashKey[EventFiringWebDriver]()


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window")


@pytest.fixture(scope="session", autouse=True)
def logging_session():
    shop = configure_logger()
    yield
    for handler in shop.handlers[:]:
        shop.removeHandler(handler)
        handler.close()


@pytest.fixture(scope="module")
def listener():
    return SeleniumEventListener()


@pytest.fixture(scope="class")
def book():
    return "Computing and Internet"


@pytest.fixture(scope="function")
def driver(request, listener):
    logger.info("Start %s", request.node.nodeid)
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    if request.config.getoption("--headless"):
        options.add_argument("--headless")
    with webdriver.Chrome(options=options) as browser:
        wrapped = EventFiringWebDriver(browser, listener)
        request.node.stash[DRIVER] = wrapped
        yield wrapped


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if not report.failed:
        if report.when == "call":
            logger.info("%s %s", report.outcome.upper(), item.nodeid)
        return

    logger.error("FAILED %s [%s]", item.nodeid, report.when)
    browser = item.stash.get(DRIVER, None)
    if browser is None or report.when == "teardown":
        return
    try:
        directory = ROOT / "screenshots"
        directory.mkdir(exist_ok=True)
        name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.name)[:90]
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        path = directory / f"{name}_{report.when}_{stamp}.png"
        if browser.save_screenshot(str(path)):
            logger.info("Screenshot saved: %s", path)
        else:
            logger.warning("Cannot write %s", path)
    except Exception as error:
        logger.warning("Screenshot failed: %s", type(error).__name__)


@pytest.fixture(scope="function")
def user():
    return User(f"qa{uuid4().hex}@example.com", uuid4().hex + "Ab1!")


@pytest.fixture(scope="function")
def registered_user(driver, user):
    page = RegistrationPage(driver)
    page.register(user)
    page.result_text()
    page.logout()
    return user


@pytest.fixture(scope="function")
def cart_with_book(driver, book):
    BooksPage(driver).add_to_cart(book)
    cart = CartPage(driver)
    cart.open_cart()
    assert book in cart.product_names(), "Precondition failed: book missing"
    return cart
