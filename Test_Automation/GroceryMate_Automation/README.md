# Grocery Mate – Test Automation

Automated UI tests for the Grocery Mate web shop (<https://grocerymate.masterschool.com>), built with
**Python, Selenium and pytest** using the **Page Object Model**.

The tests automate a selection of the manual test cases from the test execution document
(product rating, age verification for alcoholic products, shipping cost changes).

## Project structure

```
GroceryMate_Automation/
├── conftest.py              # driver fixture, login/registration/purchase fixtures, failure screenshots
├── pytest.ini               # pytest settings and HTML report configuration
├── requirements.txt
├── pages/                   # Page Object Model: one class per page / component
│   ├── base_page.py         # waits, click, type, toast helpers shared by all pages
│   ├── login.py
│   ├── create_account.py
│   ├── shop.py
│   ├── ratings.py           # product detail page: rating form, own review, edit modal
│   ├── age_verification.py  # age verification modal
│   └── checkout.py          # basket, shipping amounts, address and payment form
├── tests/
│   ├── test_ratings.py
│   ├── test_age_verification.py
│   └── test_shipping_cost.py
└── utils/
    ├── constants.py         # URLs, users, products, expected messages, shipping rules
    └── helpers.py           # date-of-birth generator, unique e-mail generator
```

## Setup

Requirements: Python 3.10+ and Google Chrome (Selenium 4 downloads the matching driver automatically).

```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
```

In PyCharm, set the project interpreter to this virtual environment and set
**Settings → Tools → Python Integrated Tools → Default test runner → pytest**.

## Running the tests

```bash
pytest                                  # all tests, HTML report is written automatically
pytest tests/test_ratings.py            # one file
pytest -m age                           # one feature (markers: ratings, age, shipping)
pytest -k "TC-39"                       # one test case by its ID
pytest --headless                       # run Chrome without a window
```

## HTML report

`pytest.ini` already contains `--html=reports/report.html --self-contained-html`, so every run
writes the report to **`reports/report.html`** (a single file you can open in any browser or attach to a ticket).
To choose another file:

```bash
pytest --html=report.html --self-contained-html
```

The report lists every test with its result and duration. For a **failed test it embeds a
screenshot** of the browser at the moment of failure.

## Automated test cases

21 tests: 12 are expected to pass and 9 are expected to fail because of application defects.

| Feature | Test cases |
|---------|-----------|
| Product rating (6) | TC-01 rate after purchase · TC-04 non-buyer cannot rate · TC-13 no stars rejected · TC-14 no second rating · TC-16 review text is shown · TC-18 edited review over 500 characters is rejected |
| Age verification (6) | TC-22 exactly 18 · TC-23 turns 18 tomorrow · TC-24 empty date · TC-25 invalid date · TC-27 future date · TC-32 not remembered in a new session |
| Shipping cost (9) | TC-33 item added · TC-36 10.50 € · TC-38 19.99 € · TC-39 20.00 € · TC-40 20.01 € · TC-34/TC-35 toggling the + / - buttons across the 20 € threshold (4 variants) |

### Expected results

| TC | Expected result | Status |
|----|-----------------|--------|
| TC-01 | Buyer's rating is accepted; the form is replaced by "You have already reviewed this product." | Pass |
| TC-04 | Non-buyer sees "You need to buy this product to tell us your opinion!" and no rating form | Pass |
| TC-13 | Submitting without stars shows "Please check your input." | Pass |
| TC-14 | A second rating of the same product is not possible | Pass |
| TC-16 | Submitted review text is displayed | **Fails** (defect) |
| TC-18 | Editing a review to 501 characters shows "Review must not be more than 500 characters." | **Fails** (defect) |
| TC-22 | Exactly 18 today: modal closes, store accessible | Pass |
| TC-23 | Turns 18 tomorrow: "You are underage. You can still browse the site, but you will not be able to view alcohol products." | Pass |
| TC-24 | Empty date: "Date of birth is required." | **Fails** (app shows the underage message) |
| TC-25 | Invalid date: "Invalid date of birth. Please use DD-MM-YYYY." | **Fails** (app shows the underage message) |
| TC-27 | Future date: "Invalid date of birth. Please use DD-MM-YYYY." | **Fails** (app shows the underage message) |
| TC-32 | Verification does not last into a new session; the modal appears again | Pass |
| TC-36 | Basket 10.50 €: shipping 5.00 € | Pass |
| TC-38 | Basket 19.99 €: shipping 5.00 € | Pass |
| TC-39 | Basket 20.00 €: shipping 0.00 € | Pass |
| TC-40 | Basket 20.01 €: shipping 0.00 € | Pass |
| TC-33 | Basket 18.00 € plus a product (20.40 €): shipping goes from 5.00 € to 0.00 € | Pass |
| TC-34/35 (4 variants) | After toggling + / - across 20 €, shipping matches the total (5.00 € below 20 €, free from 20 €) | **Fail** (defect) |

## Design notes

- **Page Object Model** – locators and page actions live in `pages/`; tests contain only steps and assertions.
- **Fixtures** – `driver` creates and quits Chrome for each test; `new_user` and `new_buyer`
  prepare test state (see `conftest.py`).
- **Parametrization** – `@pytest.mark.parametrize` runs the same test with different data
  (dates of birth, invalid inputs, basket totals).
- **No hard-coded data** – URLs, users, products, messages and shipping rules are in `utils/constants.py`.
- **Independent, repeatable tests** – rating tests register a new user and buy a product every time,
  so a user never rates the same product twice. These tests create new accounts on the shared site.
- **Stable locators** – the app has almost no ids, so locators use attributes, placeholders and
  visible text (for example the product card whose title is the product name).

## Assumptions to verify

- Toast messages are read from `//div[@role='status']` (react-hot-toast style) – confirm with real HTML if a message test fails.
- The age-verification modal appears when the Shop page opens; the tests use a date of birth of 35 years to dismiss it where it only gets in the way.
- Test data in `constants.py` (the checkout address, card data and basket prices) matches the site's current prices.