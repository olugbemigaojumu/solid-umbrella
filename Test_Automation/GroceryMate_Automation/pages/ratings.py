from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait


class ProductPage(BasePage):
    """
    Product detail page with the rating form and the review list.
    """

    DETAIL = (By.XPATH, "//section[@class='productDetailContainer']")
    TITLE = (By.XPATH, "//section[@class='productDetailContainer']//h2")
    REVIEW_COUNT = (By.XPATH, "//section[@class='productDetailContainer']//p[@class='reviews']")

    # Shown instead of the form when the user has not bought the product
    RESTRICTION_MESSAGE = (By.XPATH, "//div[@class='reviewRestriction']/p")

    # Rating form (only present for users who bought the product)
    FORM = (By.XPATH, "//section[@class='new-review-section']")
    STARS = (By.XPATH, "//div[@class='interactive-rating']/span[contains(@class,'star')]")
    REVIEW_TEXT = (By.XPATH, "//textarea[contains(@class,'new-review-form-control')]")
    CHAR_COUNTER = (By.XPATH, "//div[@class='new-review-char-counter']/span")
    SEND_BUTTON = (By.XPATH, "//button[contains(@class,'new-review-btn-send')]")
    CANCEL_BUTTON = (By.XPATH, "//button[contains(@class,'new-review-btn-cancel')]")
    SELECTED_STARS = (By.XPATH, "//div[@class='interactive-rating']/span[contains(@class,'full')]")

    # The user's own review is the only one with a '...' menu icon
    OWN_REVIEW = (By.XPATH, "//div[@class='comment'][.//div[@class='menu-icon']]")
    OWN_REVIEW_TEXT = (By.XPATH, "//div[@class='comment'][.//div[@class='menu-icon']]//p")
    OWN_MENU_ICON = (By.XPATH, "//div[@class='menu-icon']")
    OWN_REVIEW_STARS = (By.XPATH, "//div[@class='comment'][.//div[@class='menu-icon']]"
                                  "//div[@class='custom-rating']/span[contains(@class,'full')]")
    MENU_EDIT = (By.XPATH, "//div[@class='dropdown-menu']/button[normalize-space()='Edit']")
    MENU_DELETE = (By.XPATH, "//div[@class='dropdown-menu']/button[normalize-space()='Delete']")

    # 'Edit Review' modal
    EDIT_MODAL = (By.XPATH, "//div[@class='modal-overlay']//div[@class='modal'][h2='Edit Review']")
    EDIT_RATING_INPUT = (By.XPATH, "//div[@class='modal']//input[@type='number']")
    EDIT_COMMENT = (By.XPATH, "//div[@class='modal']//textarea")
    EDIT_SAVE = (By.XPATH, "//div[@class='modal']//button[normalize-space()='Save Changes']")
    EDIT_CANCEL = (By.XPATH, "//div[@class='modal']//button[normalize-space()='Cancel']")

    # Existing reviews
    REVIEWS = (By.XPATH, "//section[@class='product-comments']//div[@class='comment']")

    # ----- state -----
    def wait_until_loaded(self):
        self.wait_visible(self.DETAIL)
        return self

    def get_title(self):
        return self.get_text(self.TITLE)

    def get_review_count(self):
        return int(self.get_text(self.REVIEW_COUNT).strip("()"))

    def is_rating_form_visible(self, timeout=3):
        return self.is_visible(self.FORM, timeout)

    def get_restriction_message(self, timeout=3):
        if self.is_visible(self.RESTRICTION_MESSAGE, timeout):
            return self.get_text(self.RESTRICTION_MESSAGE)
        return ""

    def get_review_count_listed(self):
        return len(self.find_all(self.REVIEWS))

    # ----- actions -----
    def select_stars(self, count):
        self.wait.until(lambda d: len(d.find_elements(*self.STARS)) > 0)
        stars = self.find_all(self.STARS)
        assert 1 <= count <= len(stars), f"star count must be 1..{len(stars)}"
        stars[count - 1].click()
        return self

    def selected_star_count(self):
        return len(self.driver.find_elements(*self.SELECTED_STARS))

    def enter_review(self, text):
        self.type_text(self.REVIEW_TEXT, text)
        return self

    def get_char_counter(self):
        return int(self.get_text(self.CHAR_COUNTER).split("/")[0])

    def get_review_text_length(self):
        return len(self.get_attribute(self.REVIEW_TEXT, "value"))

    def send(self):
        self.click(self.SEND_BUTTON)
        return self

    def rate(self, stars, review=""):
        if stars:
            self.select_stars(stars)
        if review:
            self.enter_review(review)
        self.send()
        return self

    # ----- own review: edit -----
    def has_own_review(self, timeout=3):
        return self.is_visible(self.OWN_REVIEW, timeout)

    def get_own_review_text(self):
        return self.find(self.OWN_REVIEW_TEXT).text.strip()

    def open_edit_modal(self):
        self.click(self.OWN_MENU_ICON)
        self.click(self.MENU_EDIT)
        self.wait_visible(self.EDIT_MODAL)
        return self

    def delete_own_review(self):
        self.click(self.OWN_MENU_ICON)
        self.click(self.MENU_DELETE)
        return self

    def edit_review(self, comment, stars=None):
        if stars is not None:
            self.type_text(self.EDIT_RATING_INPUT, str(stars))
        self.type_text(self.EDIT_COMMENT, comment)
        self.click(self.EDIT_SAVE)
        return self

    def is_edit_modal_visible(self, timeout=2):
        return self.is_visible(self.EDIT_MODAL, timeout)

    def get_own_review_stars(self):
        return len(self.driver.find_elements(*self.OWN_REVIEW_STARS))

    def wait_for_review_count(self, expected, timeout=5):
        """
        After sending/deleting, the counter updates. Then we wait till visible.
        """
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_review_count() == expected
        )
        return self