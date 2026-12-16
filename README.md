# solid-umbrella
My Test Automation Portfolio


# 🧪 Software Test Engineer Portfolio

> An end-to-end demonstration of the Software Testing Life Cycle (STLC) and test automation, from requirements analysis to test reporting and automated checks.

**Author:** Olugbemiga Ojumu · Test Engineer · ISTQB Certified
**Focus:** Manual & Automated Testing · API testing · CI/CD-integrated QA · Experience in Automotive Software

---

## 📌 Overview

This repository shows how I approach quality across the full testing lifecycle. It pairs **professional-style STLC documentation** with **working test automation code**, so you can see both how I plan and think about testing and how I execute it.

**Application under test:** [Grocery Mate Demo Online Grocery Store (https://grocerymate.masterschool.com/)]

The project has two parts:

1. **STLC documentation** for Grocery Mate: requirements, test plan, test design techniques, execution and reporting.
2. **Test automation** in Python and Selenium: practice tasks that build the core skills (Tasks 1 to 3), and a Page Object Model suite of 21 automated tests for Grocery Mate that uncovers real application defects.

---

## 🗂️ Repository Structure

```
solid-umbrella/
├── STLC_Processes/
│   ├── Requirements.md                 # Requirement analysis & testability review
│   ├── Test Plan Design.md             # Scope, strategy, risks, entry/exit criteria
│   ├── Test Case Design.md             # Test cases and coverage
│   ├── EP and BVA.md                   # Equivalence partitioning & boundary value analysis
│   ├── Decision Table Testing.md       # Decision table technique
│   ├── State Transition Testing.md     # State transition technique
│   ├── Statement Coverage.md           # Statement coverage (white-box technique)
│   ├── Test Env Setup.md               # Environment, tools, test data
│   ├── Test Execution.md               # Execution results & defect log
│   └── Test Reporting.md               # Summary, metrics, conclusions
├── Test_Automation/
│   ├── Task 1/
│   │   ├── word_counter.py                                # Word counter implementation
│   │   └── test_word_counter.py                           # Tests for the word counter
│   ├── Task 2/
│   │   ├── register_user_on_automationexercise_website.py # User registration flow (automationexercise.com)
│   │   ├── saucedemo_login_automation.py                  # Login automation (saucedemo)
│   │   └── test_saucedemo_login.py                        # Pytest tests for the saucedemo login
│   ├── Task 3/
│   │   ├── Sample HTML provided.html                      # Practice HTML document
│   │   ├── xpath_task_1.md                                # XPath exercises, set 1
│   │   └── xpath_task_2.md                                # XPath exercises, set 2
│   └── GroceryMate_Automation/                            # Automated suite for the application under test
│       ├── conftest.py              # driver fixture, login/registration/purchase fixtures, failure screenshots
│       ├── pytest.ini               # pytest settings and HTML report configuration
│       ├── requirements.txt
│       ├── pages/                   # Page Object Model: one class per page / component
│       │   ├── base_page.py         # waits, click, type, toast helpers shared by all pages
│       │   ├── login.py
│       │   ├── create_account.py
│       │   ├── shop.py
│       │   ├── ratings.py           # product detail page: rating form, own review, edit modal
│       │   ├── age_verification.py  # age verification modal
│       │   └── checkout.py          # basket, shipping amounts, address and payment form
│       ├── tests/
│       │   ├── test_ratings.py
│       │   ├── test_age_verification.py
│       │   └── test_shipping_cost.py
│       └── utils/
│           ├── constants.py         # URLs, users, products, expected messages, shipping rules
│           └── helpers.py           # date-of-birth generator, unique e-mail generator
└── README.md
```

---

## 🔄 STLC Walkthrough

| Phase                   | Document              | What it demonstrates                                                                                           |
|-------------------------|-----------------------|----------------------------------------------------------------------------------------------------------------|
| 1. Requirement analysis | `Requirements.md`     | Reviewing requirements for clarity, ambiguity, and testability                                                 |
| 2. Test planning        | `Test Plan Design.md` | Scope, approach, risk assessment, entry/exit criteria                                                          |
| 3. Test case design     | `Test Case Design.md` | Structured cases using equivalence partitioning, boundary value analysis, decision tables and state transition |
| 4. Environment setup    | `Test Env Setup.md`   | Tooling, configuration, and test data preparation                                                              |
| 5. Test execution       | `Test Execution.md`   | Running cases, logging results and defects                                                                     |
| 6. Test closure         | `Test Reporting.md`   | Summarising outcomes, metrics, and lessons learned                                                             |

---

## 🤖 Test Automation

`Test_Automation` contains automated tests written in **Python** with **Selenium** and **Pytest**.

**Highlights**
- Page Object Model: locators and page actions live in page classes, tests contain only steps and assertions
- Explicit waits instead of hard sleeps for stability
- Pytest fixtures and parametrization for reusable, data-driven tests
- Assertions that map back to test cases in `Test Case Design.md`
- Stable XPath locators for pages with almost no element ids
- Self-contained HTML reports with failure screenshots

### Skill-building tasks (Tasks 1 to 3)

| Task   | Focus                                                        | Key files                                                                                                    |
|--------|--------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| Task 1 | Writing and unit-testing a small Python function             | `word_counter.py`, `test_word_counter.py`                                                                    |
| Task 2 | Selenium UI automation on public practice sites, with Pytest | `saucedemo_login_automation.py`, `test_saucedemo_login.py`, `register_user_on_automationexercise_website.py` |
| Task 3 | XPath locator strategy against a sample HTML document        | `Sample HTML provided.html`, `xpath_task_1.md`, `xpath_task_2.md`                                            |

### Grocery Mate automation (`GroceryMate_Automation`)

Automated UI tests for the Grocery Mate web shop, built with **Python, Selenium and pytest** using the **Page Object Model**. They automate a selection of the manual test cases from the test execution document, so each automated check traces back to a designed test case by its ID (for example `TC-39`).

**21 automated tests:** 12 pass and 9 are expected to fail because they expose application defects.

| Feature              | Test cases                                                                                                                                                                       |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Product rating (6)   | TC-01 rate after purchase · TC-04 non-buyer cannot rate · TC-13 no stars rejected · TC-14 no second rating · TC-16 review text is shown · TC-18 edited review over 500 characters is rejected |
| Age verification (6) | TC-22 exactly 18 · TC-23 turns 18 tomorrow · TC-24 empty date · TC-25 invalid date · TC-27 future date · TC-32 not remembered in a new session                                  |
| Shipping cost (9)    | TC-33 item added · TC-36 10.50 € · TC-38 19.99 € · TC-39 20.00 € · TC-40 20.01 € · TC-34/TC-35 toggling the + / - buttons across the 20 € threshold (4 variants)                  |

**Defects uncovered by the automation**

| TC                    | Defect                                                                                         |
|-----------------------|------------------------------------------------------------------------------------------------|
| TC-16                 | Submitted review text is not displayed                                                         |
| TC-18                 | Editing a review to 501 characters is not rejected                                             |
| TC-24, TC-25, TC-27   | Empty, invalid and future dates of birth show the underage message instead of a validation error |
| TC-34/TC-35 (4 variants) | Shipping cost is not recalculated correctly after toggling + / - across the 20 € threshold  |

**Design notes**
- **Fixtures:** `driver` creates and quits Chrome for each test; `new_user` and `new_buyer` prepare test state.
- **Parametrization:** `@pytest.mark.parametrize` runs the same test with different data (dates of birth, invalid inputs, basket totals).
- **No hard-coded data:** URLs, users, products, messages and shipping rules are in `utils/constants.py`.
- **Independent, repeatable tests:** rating tests register a new user and buy a product every time, so a user never rates the same product twice.
- **Reporting:** every run writes a self-contained report to `reports/report.html`, with a browser screenshot embedded for each failed test.

### Running the tests

```bash
# 1. Clone the repository
git clone https://github.com/olugbemigaojumu/solid-umbrella.git
cd solid-umbrella/Test_Automation/GroceryMate_Automation

# 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate           # Windows
source venv/bin/activate        # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the tests
pytest                          # all tests, HTML report is written automatically
pytest tests/test_ratings.py    # one file
pytest -m age                   # one feature (markers: ratings, age, shipping)
pytest -k "TC-39"               # one test case by its ID
pytest --headless               # run Chrome without a window
```

To run one of the skill-building tasks instead, install `selenium` and `pytest` and run, for example:

```bash
pytest "Test_Automation/Task 2/test_saucedemo_login.py" -v
```

**Prerequisites:** Python 3.10+ and Google Chrome (Selenium 4 downloads the matching driver automatically).

> See the README inside `GroceryMate_Automation` for the full expected-results table and assumptions to verify.

---

## 🛠️ Tools & Skills Demonstrated

| Area                      | Tools / Techniques                                                                                                            |
|---------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Test automation           | Python, Selenium, Pytest, Page Object Model                                                                                   |
| Reporting                 | pytest HTML reports with failure screenshots                                                                                  |
| API testing               | Postman                                                                                                                       |
| Test management & defects | Jira                                                                                                                          |
| Version control & CI/CD   | Git, GitHub                                                                                                                   |
| Test design               | Equivalence partitioning, boundary value analysis, decision tables, state transition, statement coverage, exploratory testing |
| Locator strategy          | XPath                                                                                                                         |
| Documentation             | Test plans, test cases, execution & summary reports                                                                           |

---

## 👤 About Me

I'm a Software Test Engineer, and I have worked with various top tech companies and Innovation Labs in the tech industry, including the Automotive industry. I have about 7 years of experience in software testing. I'm ISTQB certified and currently studying for the **CTAL-TM (Advanced Level Test Manager)** as I grow toward test lead and management responsibilities. My background is in Mechanical Engineering, and I'm building expertise in AI development.

📫 **Connect:** [LinkedIn](https://www.linkedin.com/in/olugbemiga-ojumu/)

---

## 🚀 Roadmap

- [ ] Expand automation coverage to more flows
- [ ] Add API test suite (Postman collection)
- [ ] Integrate tests into a CI pipeline (GitHub Actions)
- [x] Add HTML test reports (done for the Grocery Mate suite)

---

*Built to showcase practical QA skills: planning, design, execution, automation, and reporting.*