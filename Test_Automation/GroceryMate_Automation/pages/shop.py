from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from utils.constants import STORE_URL, FAVORITES_URL, CHECKOUT_URL
from utils.helpers import dob_string


class ShopPage(BasePage):
    URL = STORE_URL
    SEARCH_INPUT = (By.XPATH, "//input[@placeholder='Search Products']")
    PRODUCT_TITLES = (By.XPATH, "//div[@class='product-card']//p[@class='lead']")
    CART_ICON = (By.XPATH, "//div[@class='social-icon-cont']/div[@class='headerIcon'][3]")
    FAVORITES_ICON = (By.XPATH, "//div[@class='social-icon-cont']/div[@class='headerIcon'][2]")


    # Age-verification modal (shown on the Shop page)
    AGE_DOB_INPUT = (By.XPATH, "//div[@class='modal-content']//input[@placeholder='DD-MM-YYYY']")
    AGE_CONFIRM_BUTTON = (By.XPATH, "//div[@class='modal-content']//button[normalize-space()='Confirm']")


    # ----- dynamic locators (templates, filled in with the product / category name) -----
    CARD_XPATH = "//div[@class='product-card'][.//p[@class='lead'][normalize-space()='{name}']]"
    CARD_PRICE_XPATH = "//h5[contains(@class,'discount-price')]"
    CARD_QUANTITY_XPATH = "//input[@class='quantity']"
    CARD_CART_BUTTON_XPATH = "//button[contains(@class,'btn-cart')]"
    CARD_IMAGE_XPATH = "//img[@class='card-img-top']"
    CARD_FAVORITE_BUTTON_XPATH = "//button[contains(@class,'btn-outline-dark')]"
    CATEGORY_XPATH = "//div[contains(@class,'widget-menu')]//a[normalize-space()='{category}']"


    def _card(self, name):
        return self.CARD_XPATH.format(name=name)

    def _in_card(self, name, tail):
        return By.XPATH, self._card(name) + tail

    # ----- navigation -----
    def open_store(self, verify_age=False):
        """
        Open the shop. The age-verification modal appears on the Shop page and blocks
        clicks; pass verify_age=True to dismiss it with an adult date of birth first.
        """
        self.open(self.URL)
        self.wait_visible(self.PRODUCT_TITLES)
        if verify_age:
            self._verify_age_if_asked()
        return self

    def _verify_age_if_asked(self):
        if self.is_visible(self.AGE_DOB_INPUT, timeout=3):
            self.type_text(self.AGE_DOB_INPUT, dob_string(35))
            self.click(self.AGE_CONFIRM_BUTTON)
            self.wait.until(EC.invisibility_of_element_located(self.AGE_DOB_INPUT))

    def wait_for_product_card(self, name):
        """
        Wait for the product's card, scroll it into view, and fail with a clear message if it does not exist.
        """
        try:
            card = self.wait.until(
                EC.presence_of_element_located(
                    (
                        By.XPATH, self._card(name)
                    )
                )
            )
        except TimeoutException:
            titles = [(e.get_attribute("textContent") or "").strip()
                      for e in self.find_all(self.PRODUCT_TITLES)]
            raise AssertionError(
                f"Product {name!r} was not found in the shop after searching for it. "
                f"Titles on the page: {titles}") from None
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", card)
        return card

    def add_product_to_cart(self, name, quantity=1):
        """
        Search for a product in the store and add `quantity` of it to the basket.
        """
        self.open_store(verify_age=True)
        self.search(name)
        self.wait_for_product_card(name)
        self.set_quantity(name, quantity)
        self.add_to_cart(name)
        self.get_toast_text(timeout=3)
        return self

    def open_cart(self):
        self.open(CHECKOUT_URL)
        return self

    def open_favorites(self):
        self.open(FAVORITES_URL)
        return self

    # ----- reading -----
    def get_product_names(self):
        self.wait_visible(self.PRODUCT_TITLES)
        return [el.text.strip() for el in self.find_all(self.PRODUCT_TITLES)]

    def get_product_price(self, name):
        text = self.get_text(self._in_card(name, self.CARD_PRICE_XPATH))
        return float(text.replace("€", "").replace(",", ".").strip())

    # ----- actions -----
    def search(self, text):
        self.type_text(self.SEARCH_INPUT, text)
        return self

    def select_category(self, category):
        self.click((By.XPATH, self.CATEGORY_XPATH.format(category=category)))
        return self

    def set_quantity(self, name, quantity):
        self.type_text(self._in_card(name, self.CARD_QUANTITY_XPATH), str(quantity))
        return self

    def add_to_cart(self, name):
        self.click(self._in_card(name, self.CARD_CART_BUTTON_XPATH))
        return self

    def open_product(self, name):
        """
        Search for the product and open its detail page.
        """
        self.search(name)
        self.click(self._in_card(name, self.CARD_IMAGE_XPATH))
        return self

    def add_to_favorites(self, name):
        self.click(self._in_card(name, self.CARD_FAVORITE_BUTTON_XPATH))
        return self