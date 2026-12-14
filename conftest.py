from uuid import uuid4

import pytest
from selenium import webdriver

from models.user import User
from pages.registration_page import RegistrationPage


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run Chrome without a window")


@pytest.fixture
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    if request.config.getoption("--headless"):
        options.add_argument("--headless")
    with webdriver.Chrome(options=options) as browser:
        yield browser


@pytest.fixture
def user():
    return User(f"qa{uuid4().hex}@example.com", uuid4().hex + "Ab1!")


@pytest.fixture
def registered_user(driver, user):
    page = RegistrationPage(driver)
    page.register(user)
    page.result_text()
    page.logout()
    return user
