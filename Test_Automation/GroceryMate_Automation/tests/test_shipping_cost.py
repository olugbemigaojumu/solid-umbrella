import pytest

from pages.checkout import CheckoutPage
from pages.shop import ShopPage
from utils.constants import FREE_SHIPPING_THRESHOLD, PRICES, SHIPPING_FEE

pytestmark = pytest.mark.shipping


@pytest.fixture
def basket(driver, new_user):
    """
    A newly registered, logged-in user with an empty basket.
    """
    checkout = CheckoutPage(driver).open_page().clear_basket()
    yield checkout
    checkout.open_page().clear_basket()


def fill_basket(driver, items):
    shop = ShopPage(driver)
    for name, quantity in items.items():
        shop.add_product_to_cart(name, quantity)
    page = CheckoutPage(driver).open_page()
    in_basket = page.get_item_names()
    missing = [n for n in items if n not in in_basket]
    assert not missing, f"Products missing from the basket: {missing} (basket has: {in_basket})"
    return page


def expected_shipping(product_total):
    return 0.0 if product_total >= FREE_SHIPPING_THRESHOLD else SHIPPING_FEE


# Totals around the 20.00 EUR free-shipping threshold
BASKETS = [
    pytest.param({"Nectarines": 7}, 10.50, id="TC-36_10.50_well_below_threshold"),
    pytest.param({"Oranges": 11, "Lemons": 17}, 19.99, id="TC-38_19.99_just_below"),
    pytest.param({"Oranges": 10, "Nectarines": 5, "Funsize Apples": 2}, 20.00,
                 id="TC-39_20.00_exactly_at_threshold"),
    pytest.param({"Oranges": 9, "Nectarines": 8}, 20.01, id="TC-40_20.01_just_above"),
]


@pytest.mark.parametrize("items, product_total", BASKETS)
def test_shipping_cost_for_basket_total(driver, basket, items, product_total):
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
    page = fill_basket(driver, {"Funsize Apples": 10})
    assert page.get_product_total() == pytest.approx(18.00)
    assert page.get_shipping() == pytest.approx(SHIPPING_FEE)

    page = fill_basket(driver, {"Lemons": 4})
    page.wait_for_product_total(20.40)

    assert page.get_shipping() == pytest.approx(0.0), "Shipping should be free above 20.00 EUR"
    assert page.get_total() == pytest.approx(20.40)


STEP = PRICES["Nectarines"]

def totals_after(start_total, operations):
    """Product total after each click of a '+-+-' sequence."""
    totals, total = [], start_total
    for op in operations:
        total = round(total + (STEP if op == "+" else -STEP), 2)
        totals.append(total)
    return totals


@pytest.mark.parametrize("quantity, operations", [
    pytest.param(14, "-+-+", id="start_above_20"),
    pytest.param(13, "+-+-", id="start_below_20"),
])
def test_shipping_follows_every_toggle(driver, basket, quantity, operations):
    """
    Check the shipping line after EACH click while toggling across 20 EUR.
    """
    start = round(STEP * quantity, 2)
    page = fill_basket(driver, {"Nectarines": quantity})
    assert page.get_shipping() == pytest.approx(expected_shipping(start))

    for click_no, (op, total) in enumerate(zip(operations, totals_after(start, operations)), start=1):
        page.toggle_quantity("Nectarines", op, delay=0)
        page.wait_for_product_total(total)
        page.wait_for_shipping(expected_shipping(total))
        assert page.get_shipping() == pytest.approx(expected_shipping(total)), (
            f"Click {click_no} ('{op}'): product total {total:.2f} EUR, "
            f"shipping should be {expected_shipping(total):.2f} EUR"
        )
        assert page.get_total() == pytest.approx(total + expected_shipping(total))


@pytest.mark.parametrize("quantity, operations", [
    pytest.param(14, "-+-", id="above_20_three_clicks"),
    pytest.param(14, "-+-+-+-", id="above_20_seven_clicks"),
])
def test_shipping_is_correct_after_rapid_toggling(driver, basket, quantity, operations):
    """
    Click +/- quickly (0.1 s apart) without waiting, then check the final state.
    """
    start = round(PRICES["Nectarines"] * quantity, 2)
    final = totals_after(start, operations)[-1]
    page = fill_basket(driver, {"Nectarines": quantity})

    page.toggle_quantity("Nectarines", operations, delay=0.1)
    page.wait_for_product_total(final)
    page.wait_for_shipping(expected_shipping(final))

    assert page.get_shipping() == pytest.approx(expected_shipping(final)), (
        f"After {operations!r} the product total is {final:.2f} EUR, "
        f"shipping should be {expected_shipping(final):.2f} EUR"
    )
    assert page.get_total() == pytest.approx(final + expected_shipping(final))