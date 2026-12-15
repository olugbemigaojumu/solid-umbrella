from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage
from pages.shop import ShopPage
from utils.constants import BASE_URL, ALCOHOL_CATEGORY


class AgeVerificationPage(BasePage):
    """
    The 'Age Verification' modal shown on the Shop page.
    """

    MODAL = (By.XPATH, "//div[@class='modal-overlay']//div[@class='modal-content']")
    TITLE = (By.XPATH, "//div[@class='modal-content']/h2")
    DOB_INPUT = (By.XPATH, "//div[@class='modal-content']//input[@placeholder='DD-MM-YYYY']")
    CONFIRM_BUTTON = (By.XPATH, "//div[@class='modal-content']//button[normalize-space()='Confirm']")

    # ----- opening -----
    def open_modal(self):
        """
        Open the shop as an unverified user and make sure the modal is showing.
        """

        shop = ShopPage(self.driver).open_store()
        if not self.is_modal_visible(timeout=3):
            shop.select_category(ALCOHOL_CATEGORY)
        self.wait_visible(self.MODAL)
        return self

    def start_new_session(self):
        """
        Simulate a new browser session: forget cookies and web storage.
        """
        self.driver.delete_all_cookies()
        self.driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
        self.driver.refresh()
        return self

    # ----- actions -----
    def enter_date_of_birth(self, dob):
        self.type_text(self.DOB_INPUT, dob)
        return self

    def confirm(self):
        self.click(self.CONFIRM_BUTTON)
        return self

    def verify_with(self, dob):
        self.enter_date_of_birth(dob).confirm()
        return self

    # ----- state -----
    def is_modal_visible(self, timeout=3):
        return self.is_visible(self.MODAL, timeout)

    def wait_until_modal_closed(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(self.MODAL))
            return True
        except TimeoutException:
            return False

    def is_redirected_home(self, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: d.current_url.rstrip("/") == BASE_URL
            )
            return True
        except TimeoutException:
            return False