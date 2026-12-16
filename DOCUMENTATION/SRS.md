# Software Requirements Specification

## Purpose and scope
Validate the SauceDemo shopping flow with Selenium and Pytest. The target URL and account credentials are centralized in SOURCE_CODE/config/config.py.

## Functional requirements
- Authenticate valid, invalid, empty, and locked-out accounts with specific outcomes.
- Display six products, names, descriptions, and prices; sort by name and price.
- Add and remove products; maintain cart badge and selected line items.
- Validate required checkout fields and accept representative boundary inputs.
- Calculate subtotal, 8% tax, and total; cancel or finish checkout.
- Display order confirmation, return to products, and enforce login after logout.

## Non-functional requirements
Use explicit waits, isolate state per test, capture unique failure screenshots, support optional xdist, and generate HTML/JUnit reports. Avoid fixed delays. Keep page objects reusable and assertions explicit.

## Assumptions
Chrome and network access to SauceDemo are available. Special accounts can intentionally differ; record observed behavior separately from defects.