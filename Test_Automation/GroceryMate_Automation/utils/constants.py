"""
Central place for URLs, credentials, expected messages, and other constants.
"""

# ---------- URLs ----------
BASE_URL = "https://grocerymate.masterschool.com"
AUTH_URL = f"{BASE_URL}/auth"
STORE_URL = f"{BASE_URL}/store"
FAVORITES_URL = f"{BASE_URL}/store/favs"
CHECKOUT_URL = f"{BASE_URL}/checkout"  # the cart lives on the checkout page

# ---------- Timing ----------
DEFAULT_TIMEOUT = 10

# ---------- Test user password ----------
DEFAULT_PASSWORD = "Test123@"

# ---------- Categories ----------
ALCOHOL_CATEGORY = "Alocohol"

# ---------- Products ----------
PRODUCT_NOT_BOUGHT = "Aubergine"
PRODUCT_TO_RATE = "Celery"
REVIEW_MAX_LENGTH = 500

# ---------- Expected messages ----------
MSG_MUST_BUY_TO_RATE = "You need to buy this product to tell us your opinion!"
MSG_ALREADY_REVIEWED = "You have already reviewed this product."
MSG_CHECK_INPUT = "Please check your input."
MSG_REVIEW_TOO_LONG = "Review must not be more than 500 characters."
MSG_UNDERAGE = "You must be at least 18 years old to view alcoholic products."
MSG_DOB_REQUIRED = "Date of birth is required."
MSG_DOB_INVALID = "Invalid date of birth. Please use DD-MM-YYYY."

# ---------- Shipping rules ----------
FREE_SHIPPING_THRESHOLD = 20.00
SHIPPING_FEE = 5.00

# ---------- Checkout form data ----------
SHIPPING_ADDRESS = {"street": "Test street 1", "city": "Berlin", "postal_code": "10115"}
PAYMENT = {"card_number": "4111111111111111", "name_on_card": "Test User",
           "expiration": "12/2030", "cvv": "123"}

# ---------- Products used to build the cart ----------
PRICES = {
    "Granny Smith Apples": 2.00,
    "Aubergine": 1.00,
    "Baby Corn": 1.20,
    "Oranges": 0.89,
    "Lemons": 0.60,
}