"""
A central place for all the URLs, credentials, expected messages, and other constants.
"""

# ---------- URLs ----------
BASE_URL = "https://grocerymate.masterschool.com"
AUTH_URL = f"{BASE_URL}/auth"
STORE_URL = f"{BASE_URL}/store"
FAVORITES_URL = f"{BASE_URL}/store/favs"
CHECKOUT_URL = f"{BASE_URL}/checkout"


# ---------- Timing ----------
DEFAULT_TIMEOUT = 10


# ---------- Test user password ----------
DEFAULT_PASSWORD = "Test123@"


# ---------- Categories ----------
ALCOHOL_CATEGORY = "Alocohol"  #spelt deliberately so on the website, so we have to use it this way.


# ---------- Products ----------
PRODUCT_TO_RATE = "Oranges"      # product a new user buys and then rates
REVIEW_MAX_LENGTH = 500          # the review textarea has maxlength of 500 characters


# ---------- Expected messages ----------
MSG_MUST_BUY_TO_RATE = "You need to buy this product to tell us your opinion!"
MSG_ALREADY_REVIEWED = "You have already reviewed this product."
MSG_CHECK_INPUT = "Please check your input."
MSG_REVIEW_TOO_LONG = "Review must not be more than 500 characters." #invented this text so it can use it in the test
MSG_UNDERAGE = "You are underage. You can still browse the site, but you will not be able to view alcohol products."
MSG_DOB_REQUIRED = "Date of birth is required."   #invented this text as well so it can use it in the test
MSG_DOB_INVALID = "Invalid date of birth. Please use DD-MM-YYYY."  #invented this text as well so it can use it in the test


# ---------- Shipping rules ----------
FREE_SHIPPING_THRESHOLD = 20.00
SHIPPING_FEE = 5.00


# ---------- Checkout form data ----------
SHIPPING_ADDRESS = {"street": "Test street 1", "city": "Berlin", "postal_code": "10115"}
PAYMENT = {"card_number": "4111111111111111", "name_on_card": "Test User",
           "expiration": "12/2030", "cvv": "123"}


# ---------- Products used to build the cart ----------
PRICES = {
    "Oranges": 0.89,
    "Lemons": 0.60,
    "Loose Pears": 1.20,
    "Nectarines": 1.50,
    "Funsize Apples": 1.80,
}