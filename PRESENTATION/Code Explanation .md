## 1. Short project explanation

“This project automates functional and negative tests for the SauceDemo online
store. Python contains the test logic, Selenium drives Chrome, and Pytest runs
the cases and reports results. Page Object Model classes keep page locators and
actions separate from test assertions.”

The project tests login, inventory, cart, checkout, order totals and completion,
and logout. It tests an existing website; it does not build the store.

## 2. How one test runs

1. Pytest discovers a test in `SOURCE_CODE/tests/`.
2. The `driver` fixture in `SOURCE_CODE/conftest.py` starts a fresh Chrome
   session and gives it to the test.
3. A helper or test creates the page objects needed for the scenario.
4. Page objects use locators and shared explicit waits to interact with SauceDemo.
5. The test asserts that the observed result matches the expected result.
6. Pytest tears down the browser. After each passed or failed test call, the hook saves a unique screenshot in `SCREENSHOTS/success/` or `SCREENSHOTS/failed/`.

## 3. Important files in simple terms

| File or folder | What it does | How to explain it |
|---|---|---|
| `config/config.py` | Stores the URL, accounts, password, products, and timeout. | “Configuration lives in one place so the tests can reuse it.” |
| `conftest.py` | Starts and closes Chrome; provides a shared wait and pass/failure screenshots. | “The fixture gives each test a clean browser and always closes it.” |
| `pages/base_page.py` | Provides visible, click, fill, text, element, and URL wait helpers. | “BasePage prevents duplicate browser actions and uses explicit waits.” |
| `pages/login_page.py` | Owns login locators and login actions. | “LoginPage knows how to interact with the login screen.” |
| `pages/inventory_page.py` | Reads products, sorts them, changes cart contents, and logs out. | “InventoryPage contains product-page actions and waits for the cart badge.” |
| `pages/cart_page.py` | Reads and removes cart items and navigates onward. | “CartPage represents actions and information on the cart screen.” |
| `pages/checkout_page.py` | Fills checkout fields and waits for the next page or validation error. | “CheckoutPage handles customer information and its validation.” |
| `pages/overview_page.py` | Reads order items and totals, and finishes or cancels an order. | “OverviewPage checks the order summary and completion flow.” |
| `utilities/helpers.py` | Builds common login, cart, checkout, and overview flows. | “Helpers reduce repeated setup while each test still makes its own assertion.” |
| `tests/` | Holds test scenarios and assertions. | “Tests describe the behavior expected from the application.” |
| `tests/case_ids.py` | Adds a stable test-case ID to a test. | “IDs connect automated results to the documented catalog.” |
| `pytest.ini` | Configures test discovery and markers. | “Pytest uses this file to find tests and label their type.” |

## 4. Code concepts to explain

### Fixture and cleanup

In `conftest.py`, `@pytest.fixture` makes `driver` available to tests. The
fixture turns implicit waits off and attaches a `WebDriverWait` to the driver.
`yield` hands Chrome to the test; the `finally` block calls `quit()` afterward,
including when the test fails.

### Page Object Model and inheritance

`LoginPage(BasePage)` means `LoginPage` inherits common methods from `BasePage`.
Locators such as `(By.ID, "user-name")` identify page elements. Page classes
perform browser actions; tests check outcomes with assertions.

### Explicit waits

`WebDriverWait` waits for a condition, such as an element becoming visible or a
URL changing. This synchronizes the test with the page instead of relying on a
fixed delay. The source contains no `time.sleep()` calls.

### Parametrized login cases

`LOGIN_CASES` in `tests/test_login.py` pairs input data with a case ID and the
expected URL or error text. Pytest runs the same test function for each row. The
assertion checks the expected result for that specific input.

### Cart and sorting waits

`InventoryPage.add_product()` finds the named product card, clicks its button,
then waits until the badge count increases. `sort_products()` chooses an option
and waits until the displayed product names or prices match the sorted order.

### Pass and failure screenshots

`pytest_runtest_makereport` captures a screenshot after each passed or failed test call.
Files go to `SCREENSHOTS/success/` or `SCREENSHOTS/failed/`. A sanitized test ID,
worker name, and UUID keep parallel or repeated captures from overwriting each other.

### Currency calculations

`utilities/helpers.py` parses prices as `Decimal`. Decimal arithmetic avoids
binary floating-point rounding in subtotal, tax, and total comparisons.

## 5. PowerShell commands

Run these from the project root unless a step says otherwise.

### First-time setup

```powershell
cd "C:\Users\Thomas\Desktop\BANDOY_BSIT3A_STQA_FINAL_PROJECT_FROM_GITHUB"
cd SOURCE_CODE
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If the virtual environment is already active, install the requirements there.
The `pytest-html` package is required for the `--html` option.

### Run tests

Run from `SOURCE_CODE/`:

```powershell
python -m pytest --collect-only -q
python -m pytest
python -m pytest tests/test_login.py
python -m pytest --html=../TEST_REPORTS/test_report.html --self-contained-html --junitxml=../TEST_REPORTS/junit.xml
```

Open the report from `SOURCE_CODE/`:

```powershell
ii "..\TEST_REPORTS\test_report.html"
```

Show Chrome during a run:

```powershell
$env:HEADLESS = "0"
python -m pytest tests/test_login.py
Remove-Item Env:HEADLESS
```

After generating `junit.xml`, update the catalog and execution summary from
`SOURCE_CODE/`:

```powershell
python utilities/update_execution_artifacts.py
```

Only run `python utilities/generate_catalog.py` when intentionally rebuilding
the catalog; it can reset execution statuses.



### Verified special-account behavior

The 60-case run finished with 59 passed and 1 failed. `TC-PROD-015` uses `problem_user` to verify that product image sources are distinct; SauceDemo currently returns the same `sl-404` asset for all six products. This is the documented account-specific failure. Other transient navigation failures passed on one retry.
