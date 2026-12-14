from pages.registration_page import RegistrationPage


def test_registration(driver, user):
    page = RegistrationPage(driver)
    page.register(user)
    assert page.result_text() == "Your registration completed"
