import time

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.constants import CHECKOUT_URL
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from utils.constants import BASE_URL


def _euros(text):
    """
    '55.00€' -> 55.0, '0€' -> 0.0
    """
    return float(text.replace("€", "").replace(",", ".").strip())


class CheckoutPage(BasePage):
    """
    Basket + shipment address + payment form, all on /checkout.
    """
    URL = CHECKOUT_URL

    ITEM_TITLES = (By.XPATH, "//h5[@class='checkout-product-title']")
    REMOVE_ICONS = (By.XPATH, "//a[@class='remove-icon']")

    SHIPMENT = (By.XPATH, "//div[@class='shipment-container']/h5[2]")
    PRODUCT_TOTAL = (By.XPATH, "//div[@class='product-total-container']/h5[2]")
    TOTAL = (By.XPATH, "//div[@class='total-container']/h5[2]")
    FREE_SHIPMENT_MESSAGE = (By.XPATH, "//div[@class='free-shipment-message']")

    # shipment address + payment form (inputs have a name attribute)
    STREET = (By.XPATH, "//input[@name='street']")
    CITY = (By.XPATH, "//input[@name='city']")
    POSTAL_CODE = (By.XPATH, "//input[@name='postalCode']")
    CARD_NUMBER = (By.XPATH, "//input[@name='cardNumber']")
    NAME_ON_CARD = (By.XPATH, "//input[@name='nameOnCard']")
    EXPIRATION = (By.XPATH, "//input[@name='expiration']")
    CVV = (By.XPATH, "//input[@name='cvv']")
    BUY_NOW = (By.XPATH, "//button[@type='submit' and contains(@class,'btn-buy-now')]")

    @staticmethod
    def _item(name):
        return (f"//div[contains(@class,'checkout-card-item-container')]"
                f"[.//h5[@class='checkout-product-title'][normalize-space()='{name}']]")

    def _in_item(self, name, tail):
        return By.XPATH, self._item(name) + tail

    # ----- navigation -----
    def open_page(self):
        self.open(self.URL)
        return self

    # ----- basket -----
    def get_item_names(self):
        """
        Basket item names. Uses textContent because .text is empty while the
        item is still animating in.
        """
        try:
            WebDriverWait(self.driver, 5).until(
                lambda d: any((el.get_attribute("textContent") or "").strip()
                              for el in d.find_elements(*self.ITEM_TITLES)))
        except TimeoutException:
            return []
        return [(el.get_attribute("textContent") or "").strip()
                for el in self.find_all(self.ITEM_TITLES)]

    def get_quantity(self, name):
        element = self.find(self._in_item(name, "//input[@class='quantity-input']"))
        return int(element.get_attribute("value"))

    def increase_quantity(self, name):
        self.click(self._in_item(name, "//button[@class='plus']"))
        return self

    def decrease_quantity(self, name):
        self.click(self._in_item(name, "//button[@class='minus']"))
        return self

    def toggle_quantity(self, name, operations, delay=0.1):
        """
        Click the + / - buttons of a product in sequence, e.g. '+-+-'. `delay` is the
        pause between clicks in seconds (a fast user clicks every 0.1-0.3 s).
        """
        for op in operations:
            if op == "+":
                self.increase_quantity(name)
            elif op == "-":
                self.decrease_quantity(name)
            else:
                raise ValueError(f"Unknown operation {op!r}, use '+' or '-'")
            time.sleep(delay)
        return self

    def remove_item(self, name):
        self.click(self._in_item(name, "//a[@class='remove-icon']"))
        return self

    def clear_basket(self):
        """
        Remove every item (the basket may be stored on the server between sessions).
        """
        while self.find_all(self.REMOVE_ICONS):
            before = len(self.find_all(self.REMOVE_ICONS))
            self.find_all(self.REMOVE_ICONS)[0].click()
            self.wait.until(lambda d: len(d.find_elements(*self.REMOVE_ICONS)) < before)
        return self

    # ----- amounts and totals -----
    def get_shipping(self):
        return _euros(self.get_text(self.SHIPMENT))

    def get_product_total(self):
        return _euros(self.get_text(self.PRODUCT_TOTAL))

    def get_total(self):
        return _euros(self.get_text(self.TOTAL))

    def wait_for_product_total(self, expected, timeout=5):
        """
        The basket updates after a click; wait until the product total shows `expected`.
        """
        WebDriverWait(self.driver, timeout).until(
            lambda d: abs(self.get_product_total() - expected) < 0.005
        )
        return self

    def wait_for_shipping(self, expected, timeout=2):
        """
        Give the page a short moment to update the shipping line.
        """
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: abs(self.get_shipping() - expected) < 0.005)
        except TimeoutException:
            pass
        return self

    # ----- buying -----
    def fill_shipping_address(self, street, city, postal_code):
        self.type_text(self.STREET, street)
        self.type_text(self.CITY, city)
        self.type_text(self.POSTAL_CODE, postal_code)
        return self

    def fill_payment(self, card_number, name_on_card, expiration, cvv):
        self.type_text(self.CARD_NUMBER, card_number)
        self.type_text(self.NAME_ON_CARD, name_on_card)
        self.type_text(self.EXPIRATION, expiration)
        self.type_text(self.CVV, cvv)
        return self

    def click_buy_now(self):
        self.click(self.BUY_NOW)
        return self

    def wait_until_redirected_home(self):
        """
        After 'Buy now' the app redirects to the home page (there is no confirmation page).
        """
        self.wait.until(lambda d: d.current_url.rstrip("/") == BASE_URL)
        return self

    def buy(self, address, payment):
        self.fill_shipping_address(address["street"], address["city"], address["postal_code"])
        self.fill_payment(payment["card_number"], payment["name_on_card"],
                          payment["expiration"], payment["cvv"])
        self.click_buy_now()
        return self