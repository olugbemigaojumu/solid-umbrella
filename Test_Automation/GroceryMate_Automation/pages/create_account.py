from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.constants import AUTH_URL


class CreateAccountPage(BasePage):
    """Registration view of /auth (reached via 'Create a new account')."""
    URL = AUTH_URL

    # The registration form has no ids/names, so anchor on type + placeholder + class.
    FULL_NAME_INPUT = (By.XPATH, "//input[@type='text' and @placeholder='Full Name']")
    EMAIL_INPUT = (By.XPATH, "//input[@type='email' and @placeholder='Email address']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and @placeholder='Password']")
    SIGN_UP_BUTTON = (By.XPATH, "//button[@type='submit' and contains(@class,'submit-btn')]")
    LOGIN_LINK = (By.XPATH, "//a[contains(@class,'switch-link')]")
    HOME_LINK = (By.XPATH, "//a[contains(@class,'home-link')]")

    def open_page(self):
        """Open /auth and switch to the registration view."""
        self.open(self.URL)
        self.click((By.XPATH, "//a[contains(@class,'switch-link')]"))  # 'Create a new account'
        self.wait_visible(self.FULL_NAME_INPUT)
        return self

    def enter_full_name(self, name):
        self.type_text(self.FULL_NAME_INPUT, name)
        return self

    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_sign_up(self):
        self.click(self.SIGN_UP_BUTTON)
        return self

    def register(self, full_name, email, password):
        self.enter_full_name(full_name).enter_email(email).enter_password(password).click_sign_up()
        return self

    def is_registration_form_visible(self, timeout=3):
        return self.is_visible(self.FULL_NAME_INPUT, timeout)

    def wait_until_redirected_to_login(self):
        """After a successful sign up the app switches to the login view
        (Full Name field disappears, button label becomes 'Sign In')."""
        self.wait_visible((By.XPATH, "//button[@type='submit'][normalize-space()='Sign In']"))
        return not self.is_registration_form_visible(timeout=1)

    def go_to_login(self):
        self.click(self.LOGIN_LINK)
        return self

    def go_to_home(self):
        self.click(self.HOME_LINK)
        return self