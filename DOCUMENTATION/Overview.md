# Project Overview

This project automates SauceDemo shopping flows with Python, Selenium WebDriver, Pytest, and Page Object Model classes. The 60-case suite covers login, inventory, cart, checkout, order completion, and logout. Each test receives its own Chrome session and uses explicit waits.

## Latest verified execution

The full run on 16-Dec-2026 collected 60 tests: 59 passed, 1 failed, and 0 were skipped; one retry occurred. The sole persistent failure is `TC-PROD-015`, which confirms that `problem_user` serves the same `sl-404` image source for all six product cards. This account-specific behavior is recorded in the issue log and failure screenshot. Earlier transient navigation timeouts passed on a single retry.
