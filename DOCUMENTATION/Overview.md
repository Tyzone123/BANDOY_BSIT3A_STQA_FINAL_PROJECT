# Project Overview

This project automates functional, negative, boundary, and regression checks for SauceDemo. Pytest runs isolated browser cases; Selenium drives Chrome; page objects keep locators and UI actions separate from test assertions.

Scope covers authentication, inventory, sorting, cart, checkout information, order overview, completion, and logout. The catalog contains 58 cases. Special accounts are checked for login access; UI anomalies require observation and reproducibility before being logged as defects.
## Observed run

Final execution completed with 58 passed, 0 failed, 0 skipped. Initial automation failures were fixed and are logged as script issues, not SauceDemo defects. The suite verified authentication outcomes for the locked account and four special accounts; deeper account-specific UI behavior remains uncharacterized.
