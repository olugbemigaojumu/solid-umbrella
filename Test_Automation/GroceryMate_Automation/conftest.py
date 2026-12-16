import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pytest_html import extras
from pages.checkout import CheckoutPage
from pages.create_account import CreateAccountPage
from pages.login import LoginPage
from pages.shop import ShopPage
from utils.constants import DEFAULT_PASSWORD, PAYMENT, SHIPPING_ADDRESS
from utils.helpers import unique_email, unique_name


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", default=False,
                     help="Run Chrome without a visible window")


@pytest.fixture
def driver(request):
    options = Options()
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    drv = webdriver.Chrome(options=options)
    if not request.config.getoption("--headless"):
        drv.maximize_window()
    request.node.driver = drv  # lets the report hook find it
    yield drv
    drv.quit()


@pytest.fixture
def new_user(driver):
    """
    Registers a brand-new user, logs in, and returns the e-mail (no purchase made).
    """
    email = unique_email("user")
    register = CreateAccountPage(driver).open_page()
    register.register(unique_name(), email, DEFAULT_PASSWORD)
    assert register.wait_until_redirected_to_login(), "Registration should lead to the login view"
    LoginPage(driver).login(email, DEFAULT_PASSWORD).wait_until_login_completed()
    return email


@pytest.fixture
def new_buyer(driver, new_user):
    """
    Factory fixture: new_buyer('Celery') buys the product as the freshly registered user
    (the browser is already logged in as that user) and returns the user's e-mail.
    """
    def _buy(product, quantity=1):
        ShopPage(driver).add_product_to_cart(product, quantity)
        checkout = CheckoutPage(driver).open_page()
        assert product in checkout.get_item_names(), f"{product!r} should be in the basket before buying"
        checkout.buy(SHIPPING_ADDRESS, PAYMENT).wait_until_redirected_home()
        return new_user
    return _buy


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Attach a screenshot to the HTML report when a test fails.
    """
    outcome = yield
    report = outcome.get_result()
    if report.when in ("setup", "call") and report.failed:
        drv = getattr(item, "driver", None)
        if drv is not None:
            png = drv.get_screenshot_as_base64()
            report.extras = getattr(report, "extras", []) + [extras.png(png, "Failure screenshot")]