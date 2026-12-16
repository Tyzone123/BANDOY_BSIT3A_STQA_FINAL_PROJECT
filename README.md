# BANDOY BSIT3A STQA Final Project

Selenium and Pytest automation for SauceDemo using the Page Object Model.

## Setup

Install Python and Chrome. From `SOURCE_CODE/` in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

## Run the suite

Run from `SOURCE_CODE/`:

```powershell
py -m pytest --html=../TEST_REPORTS/test_report.html --self-contained-html --junitxml=../TEST_REPORTS/junit.xml
```

The project retries a transient failed test once. Reports show the final result for each test. Passing and failing screenshots are saved in `SCREENSHOTS/success/` and `SCREENSHOTS/failed/`.

## Coverage

There are 60 uniquely identified cases: login 11, inventory 15, cart 10, checkout 9, overview 6, order completion 4, and logout 5. The suite covers login validation, sorting, cart and checkout flows, totals, order completion, logout, and special accounts.

Latest full run (16-Dec-2026): 60 cases collected, 59 passed, 1 failed, 0 skipped, with 1 retry. The remaining failure is `TC-PROD-015`: `problem_user` returned the same `sl-404` image source for all six products. This is a reproducible SauceDemo special-account behavior documented in the issue log; if the app changes, this test may pass.

## Structure

- `SOURCE_CODE/`: config, fixtures, POM pages, helpers, and tests
- `DOCUMENTATION/`: project and test documentation
- `TEST_CASES/`: 60-case catalog
- `TEST_REPORTS/`: HTML and JUnit reports
- `SCREENSHOTS/`: success and failure evidence
- `BUG_REPORTS/`: defect template and issue log
- `PRESENTATION/`: code explanation
