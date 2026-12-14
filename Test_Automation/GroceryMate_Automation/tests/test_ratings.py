"""Product rating tests (7 selected test cases). Each test registers a NEW user, so the tests
are repeatable: a user can rate a product only once."""
import pytest

from pages.ratings import ProductPage
from pages.shop import ShopPage
from utils.constants import (
    MSG_ALREADY_REVIEWED,
    MSG_CHECK_INPUT,
    MSG_MUST_BUY_TO_RATE,
    MSG_REVIEW_TOO_LONG,
    PRODUCT_NOT_BOUGHT,
    PRODUCT_TO_RATE,
    REVIEW_MAX_LENGTH,
)

pytestmark = pytest.mark.ratings

REVIEW_50_CHARS = "Fresh and crunchy, good value for the price, fine."


def open_product(driver, name):
    ShopPage(driver).open_store(verify_age=True).open_product(name)
    return ProductPage(driver).wait_until_loaded()


@pytest.fixture
def buyer_page(driver, new_buyer):
    """A freshly registered user who bought PRODUCT_TO_RATE, standing on its product page."""
    new_buyer(PRODUCT_TO_RATE)
    return open_product(driver, PRODUCT_TO_RATE)


def test_buyer_can_rate_product(buyer_page):
    """TC-01 - core happy path."""
    count_before = buyer_page.get_review_count()

    buyer_page.rate(4, REVIEW_50_CHARS)

    buyer_page.wait_for_review_count(count_before + 1)
    assert buyer_page.has_own_review(), "The new rating should be listed"
    assert buyer_page.get_own_review_stars() == 4, "The rating should show 4 stars"
    assert buyer_page.get_restriction_message() == MSG_ALREADY_REVIEWED


def test_user_without_purchase_cannot_rate(driver, new_user):
    """TC-04 - only buyers may rate (integrity of ratings)."""
    page = open_product(driver, PRODUCT_TO_RATE)

    assert page.get_restriction_message() == MSG_MUST_BUY_TO_RATE
    assert not page.is_rating_form_visible(timeout=1), "Rating form must not be shown to a non-buyer"


def test_buying_one_product_does_not_allow_rating_another(driver, new_buyer):
    """TC-05"""
    new_buyer(PRODUCT_TO_RATE)
    page = open_product(driver, PRODUCT_NOT_BOUGHT)

    assert page.get_restriction_message() == MSG_MUST_BUY_TO_RATE
    assert not page.is_rating_form_visible(timeout=1)


def test_submit_without_stars_is_rejected(buyer_page):
    """TC-13"""
    count_before = buyer_page.get_review_count()

    buyer_page.send()

    message = buyer_page.get_toast_text()
    assert message == MSG_CHECK_INPUT, f"Expected {MSG_CHECK_INPUT!r}, got {message!r}"
    assert buyer_page.get_review_count() == count_before, "No rating may be saved without stars"


def test_user_cannot_rate_same_product_twice(driver, buyer_page):
    """TC-14 (UI part)"""
    count_before = buyer_page.get_review_count()
    buyer_page.rate(4)
    buyer_page.wait_for_review_count(count_before + 1)

    driver.refresh()
    page = ProductPage(driver).wait_until_loaded()

    assert not page.is_rating_form_visible(timeout=2), "Form must stay hidden after a rating"
    assert page.get_restriction_message() == MSG_ALREADY_REVIEWED
    assert page.get_review_count() == count_before + 1, "Only one rating may exist for this user"


def test_submitted_review_text_is_shown(buyer_page):
    """TC-16 - known defect: the text is saved but not displayed after submitting."""
    buyer_page.rate(4, REVIEW_50_CHARS)

    assert buyer_page.has_own_review()
    assert buyer_page.get_own_review_text() == REVIEW_50_CHARS, "The review text should be shown"


def test_edited_review_over_max_length_is_rejected(buyer_page):
    """TC-18 - known defect: text over 500 characters is accepted when editing."""
    buyer_page.rate(3, "a" * REVIEW_MAX_LENGTH)
    buyer_page.open_edit_modal()

    buyer_page.edit_review("b" * (REVIEW_MAX_LENGTH + 1))

    message = buyer_page.get_toast_text()
    assert message == MSG_REVIEW_TOO_LONG, (
        f"Expected {MSG_REVIEW_TOO_LONG!r} for {REVIEW_MAX_LENGTH + 1} characters, got {message!r}"
    )   