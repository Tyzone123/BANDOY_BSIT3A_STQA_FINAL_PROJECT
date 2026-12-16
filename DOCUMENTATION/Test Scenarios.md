# Test Scenarios

- Login: valid, invalid username/password, missing values, locked account, and special-account authentication.
- Inventory: page and product data, action controls, add/remove badge, A-Z, Z-A, low-high, and high-low sorting. `problem_user` product images are checked for reuse of a single image asset.
- Cart: empty/populated states, names, prices, quantity, removal, continue shopping, checkout, browser back, and retained items.
- Checkout: valid data, each required field, all-empty, one-character values, numeric/alphanumeric postal values, and punctuation.
- Overview: selected items, subtotal, 8% tax, grand total, cancel, and finish.
- Order: confirmation view and message, return home, and cleared cart.
- Logout: sign out, direct-route protection, refresh, re-login, and logout after cart use.

The CSV catalog contains explicit IDs, data, steps, expected and actual results, status, and remarks for each case. `pytest.ini` retries one transient failure; persistent failures remain visible in the final report.
