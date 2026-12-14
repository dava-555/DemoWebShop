from pages.login_page import LoginPage


def test_login(driver, registered_user):
    page = LoginPage(driver)
    page.login(registered_user)
    assert page.logout_is_visible()
