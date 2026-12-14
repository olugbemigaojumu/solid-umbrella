import pytest

from pages.checkout import CheckoutPage
from pages.shop import ShopPage
from utils.constants import FREE_SHIPPING_THRESHOLD, PRICES, SHIPPING_FEE

pytestmark = pytest.mark.shipping

APPLES = "Granny Smith Apples"


@pytest.fixture
def basket(driver, new_user):
    """A freshly registered, logged-in user with an empty basket (cleaned up afterwards)."""
    checkout = CheckoutPage(driver).open_page().clear_basket()
    yield checkout
    checkout.open_page().clear_basket()


def fill_basket(driver, items):
    shop = ShopPage(driver)
    for name, quantity in items.items():
        shop.add_product_to_cart(name, quantity)
    return CheckoutPage(driver).open_page()


def expected_shipping(product_total):
    return 0.0 if product_total >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE


# Boundary values around the 20.00 EUR free-shipping threshold
BASKETS = [
    pytest.param({"Aubergine": 10}, 10.00, id="TC-36_10.00_below_threshold"),
    pytest.param({"Oranges": 11, "Lemons": 17}, 19.99, id="TC-38_19.99_just_below"),
    pytest.param({APPLES: 10}, 20.00, id="TC-39_20.00_exactly_at_threshold"),
    pytest.param({"Oranges": 9, "Baby Corn": 10}, 20.01, id="TC-40_20.01_just_above"),
]


@pytest.mark.parametrize("items, product_total", BASKETS)
def test_shipping_cost_for_basket_total(driver, basket, items, product_total):
    # sanity check of the test data itself
    assert round(sum(PRICES[n] * q for n, q in items.items()), 2) == product_total

    page = fill_basket(driver, items)

    assert page.get_product_total() == pytest.approx(product_total), "Basket product total"
    assert page.get_shipping() == pytest.approx(expected_shipping(product_total)), (
        f"Shipping for a {product_total:.2f}EUR basket"
    )
    assert page.get_total() == pytest.approx(product_total + expected_shipping(product_total)), (
        "Total must equal products + shipping"
    )


def test_shipping_disappears_when_item_added(driver, basket):
    """TC-33: 18.00 EUR (shipping 5.00) + a 2.00 EUR product => 20.00 EUR, shipping 0.00"""
    page = fill_basket(driver, {APPLES: 9})
    assert page.get_shipping() == pytest.approx(SHIPPING_FEE)

    page = fill_basket(driver, {"Aubergine": 2})
    page.wait_for_product_total(20.00)

    assert page.get_shipping() == pytest.approx(0.0), "Shipping should be free at 20.00EUR"
    assert page.get_total() == pytest.approx(20.00)


def test_shipping_appears_when_item_removed(driver, basket):
    """TC-34 - known defect: shipping stays 0.00EUR after the total drops below 20EUR."""
    page = fill_basket(driver, {APPLES: 10})
    assert page.get_shipping() == pytest.approx(0.0)

    page.decrease_quantity(APPLES).wait_for_product_total(18.00)

    assert page.get_shipping() == pytest.approx(SHIPPING_FEE), "Shipping 5.00EUR should apply below 20EUR"
    assert page.get_total() == pytest.approx(23.00)


def test_shipping_updates_when_quantity_changes(driver, basket):
    """TC-35 - known defect: shipping is not updated when the quantity changes."""
    page = fill_basket(driver, {APPLES: 9})
    assert page.get_shipping() == pytest.approx(SHIPPING_FEE)
    assert page.get_total() == pytest.approx(23.00)

    page.increase_quantity(APPLES).wait_for_product_total(20.00)

    assert page.get_shipping() == pytest.approx(0.0), "Shipping should be free once the total reaches 20.00 EUR"
    assert page.get_total() == pytest.approx(20.00)