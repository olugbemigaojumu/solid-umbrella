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

| Feature | Test cases |
|---------|-----------|
| Product rating | TC-01 rate after purchase · TC-04 non-buyer cannot rate · TC-05 buying one product does not allow rating another · TC-13 no stars rejected · TC-14 no second rating · TC-16 review text is shown · TC-18 edited review over 500 characters is rejected |
| Age verification | TC-22 exactly 18 · TC-23 turns 18 tomorrow · TC-30 minor denied · TC-24 empty date · TC-25 invalid date · TC-27 future date · TC-32 not remembered in a new session |
| Shipping cost | TC-33 item added · TC-34 item removed · TC-35 quantity changed · TC-36 10.00 € · TC-38 19.99 € · TC-39 20.00 € · TC-40 20.01 € |

### Selection criteria

1. **Risk / security** – cases where a failure lets something through that must be blocked
   (underage access, ratings by non-buyers) or charges the customer wrongly (shipping).
2. **Core happy path** – at least one case showing the feature works.
3. **Boundary values** – exactly 18 years, the 20.00 € free-shipping threshold and its neighbours.
4. **One case per equivalence class** – similar inputs expecting the same result are not repeated.
5. **Known defects** – failed manual cases that are still relevant stay in, so the report shows them.

## Known failing tests (application defects)

These tests are expected to fail until the application is fixed; they are real assertions, not skipped.

| Test case | Defect |
|-----------|--------|
| TC-16 | Review text is saved but not displayed after submitting |
| TC-18 | Review longer than 500 characters is accepted when editing |
| TC-24, TC-25, TC-27 | Age modal accepts empty, invalid and future dates |
| TC-34, TC-35 | Shipping cost is not updated when an item is removed or the quantity changes |

Not automated: TC-37 (the app has no order summary page).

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