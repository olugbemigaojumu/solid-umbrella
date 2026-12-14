import pytest

from pages.age_verification import AgeVerificationPage
from pages.shop import ShopPage
from utils.constants import (
    ALCOHOL_CATEGORY,
    MSG_DOB_INVALID,
    MSG_DOB_REQUIRED,
    MSG_UNDERAGE,
)
from utils.helpers import dob_string

pytestmark = pytest.mark.age

# NOTE: TC-24..27 are known defects in the manual run ("Modal accepts No or Any Value").
# They are kept as real assertions so the HTML report shows the defect.
# To silence a known defect, wrap the param, e.g.
#   pytest.param(..., marks=pytest.mark.xfail(reason="issue #4"))


@pytest.mark.parametrize(
    "dob",
    [
        pytest.param(dob_string(18), id="TC-22_exactly_18_today"),
    ],
)
def test_adult_passes_age_verification(driver, dob):
    modal = AgeVerificationPage(driver).open_modal()
    modal.verify_with(dob)

    assert modal.wait_until_modal_closed(), f"Modal should close for an adult (DOB {dob})"
    # the alcoholic products must now be accessible
    ShopPage(driver).select_category(ALCOHOL_CATEGORY)
    assert len(ShopPage(driver).get_product_names()) > 0, "Alcoholic products should be shown after verification"


@pytest.mark.parametrize(
    "dob",
    [
        pytest.param(dob_string(18, extra_days=1), id="TC-23_turns_18_tomorrow"),
        pytest.param(dob_string(12), id="TC-30_minor_12"),
    ],
)
def test_underage_is_denied_and_redirected_home(driver, dob):
    modal = AgeVerificationPage(driver).open_modal()
    modal.verify_with(dob)

    message = modal.get_toast_text()
    assert message == MSG_UNDERAGE, f"Expected {MSG_UNDERAGE!r} for DOB {dob}, got {message!r}"
    assert modal.is_redirected_home(), f"Underage user should be redirected to the home page, got {driver.current_url}"


@pytest.mark.parametrize(
    "dob, expected_message",
    [
        pytest.param("", MSG_DOB_REQUIRED, id="TC-24_empty"),
        pytest.param("25/13/1990", MSG_DOB_INVALID, id="TC-25_invalid_date"),
        pytest.param(dob_string(0, extra_days=1), MSG_DOB_INVALID, id="TC-27_future_date"),
    ],
)
def test_invalid_date_of_birth_is_rejected(driver, dob, expected_message):
    modal = AgeVerificationPage(driver).open_modal()
    modal.verify_with(dob)

    message = modal.get_toast_text()
    assert message == expected_message, f"Input {dob!r}: expected {expected_message!r}, got {message!r}"
    assert modal.is_modal_visible(), f"Modal should stay open for invalid input {dob!r}"


def test_verification_does_not_last_beyond_session(driver):
    """TC-32 - verification must not be remembered in a new session."""
    modal = AgeVerificationPage(driver).open_modal()
    modal.verify_with(dob_string(35))
    assert modal.wait_until_modal_closed(), "Modal should close after valid verification"

    modal.start_new_session()
    ShopPage(driver).open_store()
    assert modal.is_modal_visible(timeout=5), "Modal should appear again in a new session"