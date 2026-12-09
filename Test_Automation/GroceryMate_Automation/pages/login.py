from selenium.webdriver.common.by import By
from pages.base_page import BasePage



class LoginPage(BasePage):
    URL = "https://grocerymate.masterschool.com/auth"

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")


    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_login_button(self):
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, username, password):
        self.enter_username(username).enter_password(password).click_login_button()