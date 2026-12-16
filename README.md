## Setup
Install Python 3.10+ and Google Chrome. From SOURCE_CODE/, create a virtual environment and install requirements:
    py -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

## Run
Run from SOURCE_CODE/:
    pytest
    pytest tests/test_login.py
    pytest --html=../TEST_REPORTS/test_report.html --self-contained-html --junitxml=../TEST_REPORTS/junit.xml
    pytest -n auto --html=../TEST_REPORTS/test_report.html --self-contained-html --junitxml=../TEST_REPORTS/junit.xml

The HTML report is self-contained. Set HEADLESS=0 to see Chrome. Passed screenshots are written to SCREENSHOTS/success/ and failed screenshots to SCREENSHOTS/failed/. Parallel execution is optional.

## Structure
SOURCE_CODE/ framework, page objects, fixtures, helpers, tests
DOCUMENTATION/ overview, SRS, test plan/scenarios, execution summary, manual, architecture
TEST_CASES/test_case_catalog.csv structured test case catalog
TEST_REPORTS/ HTML, JUnit, and execution outputs
SCREENSHOTS/ failure evidence
BUG_REPORTS/ template and log
PRESENTATION/ oral defense outline

## Coverage
There are 60 uniquely identified cases: login 11, inventory 15, cart 10, checkout information 9, overview 6, order completion 4, logout 5. Every case uses a fresh browser fixture. Special-account tests check login access; additional account-specific UI behavior should be recorded only when observed and reproducible.
## Latest execution

The saved JUnit report records 58 passing cases from the previous suite. The catalog now has 60 cases; the two newly added cart cases have not been run yet. Rerun the full suite and regenerate both reports before reporting final results.

Test count by file:
- test_login.py: 11
- test_inventory.py: 15
- test_cart.py: 10
- test_checkout.py: 9
- test_order.py: 10 (6 overview and 4 order cases)
- test_logout.py: 5

## Account behavior observed

locked_out_user was rejected with the lockout response. problem_user, performance_glitch_user, error_user, and visual_user all reached inventory. This suite checks their login behavior only; it does not claim to characterize their product-level UI anomalies.
