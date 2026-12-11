from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.constants import DEFAULT_TIMEOUT


class BasePage:
    # Toast messages (react-hot-toast style). UNVERIFIED locator: confirm with real HTML.
    TOAST = (By.XPATH, "//div[@role='status']")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ----- navigation -----
    def open(self, url):
        self.driver.get(url)
        return self

    @property
    def current_url(self):
        return self.driver.current_url

    def wait_for_url_contains(self, fragment):
        self.wait.until(EC.url_contains(fragment))

    def wait_for_url_not_contains(self, fragment):
        self.wait.until(lambda d: fragment not in d.current_url)

    # ----- finding -----
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def is_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_present(self, locator, timeout=3):
        """True if the element is in the DOM (it may still be invisible, e.g. animated on scroll)."""
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # ----- actions -----
    def click(self, locator):
        """Click an element. If a toast (or another overlay) covers it, scroll it into
        view and click it with JavaScript instead."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();", element)

    def js_click(self, locator):
        el = self.find(locator)
        self.driver.execute_script("arguments[0].click();", el)

    def type_text(self, locator, text, clear=True):
        el = self.wait_visible(locator)
        if clear:
            el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.wait_visible(locator).text.strip()

    def get_attribute(self, locator, name):
        return self.find(locator).get_attribute(name)

    # ----- toast messages -----
    def get_toast_text(self, timeout=5):
        try:
            el = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.TOAST)
            )
            return el.text.strip()
        except TimeoutException:
            return ""