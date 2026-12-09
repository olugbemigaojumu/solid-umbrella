from pages.login_page import LoginPage


def test_success_login(driver):
    login_page = LoginPage(driver)
    login_page.open(LoginPage.URL).login("Test@testmail.com", "secretTestPassword")