from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.constants import AUTH_URL


class LoginPage(BasePage):
    URL = AUTH_URL

    # The form has no ids/names, so we anchor on type + placeholder + class.
    EMAIL_INPUT = (By.XPATH, "//input[@type='email' and @placeholder='Email address']")
    PASSWORD_INPUT = (By.XPATH, "//input[@type='password' and @placeholder='Password']")
    SIGN_IN_BUTTON = (By.XPATH, "//button[@type='submit' and contains(@class,'submit-btn')]")
    CREATE_ACCOUNT_LINK = (By.XPATH, "//a[contains(@class,'switch-link')]")
    HOME_LINK = (By.XPATH, "//a[contains(@class,'home-link')]")
    # Footer 'My Account' link shown only when logged in (it points to /auth, but is not 'Sign In')
    LOG_OUT_LINK = (By.XPATH, "//a[normalize-space()='Log Out']")

    def open_page(self):
        self.open(self.URL)
        self.wait_visible(self.EMAIL_INPUT)
        return self

    def enter_email(self, email):
        self.type_text(self.EMAIL_INPUT, email)
        return self

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_sign_in(self):
        self.click(self.SIGN_IN_BUTTON)
        return self

    def login(self, email, password):
        self.enter_email(email).enter_password(password).click_sign_in()
        return self

    def go_to_create_account(self):
        self.click(self.CREATE_ACCOUNT_LINK)
        return self

    def go_to_home(self):
        self.click(self.HOME_LINK)
        return self

    def wait_until_login_completed(self):
        """A successful login redirects to the home page and the footer shows 'Log Out'.
        The footer is animated on scroll (react-reveal), so check presence, not visibility."""
        self.find(self.LOG_OUT_LINK)
        return self

    def is_logged_in(self, timeout=5):
        return self.is_present(self.LOG_OUT_LINK, timeout)