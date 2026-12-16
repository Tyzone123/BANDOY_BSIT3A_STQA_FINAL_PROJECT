import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "TEST_CASES" / "test_case_catalog.csv"
CASES = [
("TC-LOGIN-001","Login","Valid standard-user login","standard_user / secret_sauce","Inventory page opens."),
("TC-LOGIN-002","Login","Invalid username","invalid_user / secret_sauce","Authentication error is shown."),
("TC-LOGIN-003","Login","Invalid password","standard_user / wrong_password","Authentication error is shown."),
("TC-LOGIN-004","Login","Empty username","blank / secret_sauce","Username-required error is shown."),
("TC-LOGIN-005","Login","Empty password","standard_user / blank","Password-required error is shown."),
("TC-LOGIN-006","Login","Both credentials empty","blank / blank","Username-required validation is shown."),
("TC-LOGIN-007","Login","Locked-out account","locked_out_user / secret_sauce","Locked-out error is shown."),
("TC-LOGIN-008","Login","Problem user login","problem_user / secret_sauce","Inventory opens; account behavior can be characterized."),
("TC-LOGIN-009","Login","Performance glitch user login","performance_glitch_user / secret_sauce","Inventory opens within explicit wait."),
("TC-LOGIN-010","Login","Error user login","error_user / secret_sauce","Inventory opens; account behavior can be characterized."),
("TC-LOGIN-011","Login","Visual user login","visual_user / secret_sauce","Inventory opens; account behavior can be characterized."),
("TC-PROD-001","Inventory","Inventory page loads","standard_user","Products title and inventory appear."),
("TC-PROD-002","Inventory","Product count","standard_user","Six products are displayed."),
("TC-PROD-003","Inventory","Product names","standard_user","Expected six names appear in default order."),
("TC-PROD-004","Inventory","Product prices","standard_user","All prices parse as positive currency."),
("TC-PROD-005","Inventory","Product descriptions","standard_user","Six non-empty descriptions appear."),
("TC-PROD-006","Inventory","Add controls","standard_user","Each product has an enabled action button."),
("TC-PROD-007","Inventory","Add one product","Sauce Labs Backpack","Cart badge shows 1."),
("TC-PROD-008","Inventory","Add multiple products","First two products","Cart badge shows 2."),
("TC-PROD-009","Inventory","Remove product from inventory","Sauce Labs Backpack","Cart badge returns to 0."),
("TC-PROD-010","Inventory","Sort names A-Z","sort=az","Names are ascending alphabetically."),
("TC-PROD-011","Inventory","Sort names Z-A","sort=za","Names are descending alphabetically."),
("TC-PROD-012","Inventory","Sort prices low-high","sort=lohi","Prices are ascending."),
("TC-PROD-013","Inventory","Sort prices high-low","sort=hilo","Prices are descending."),
("TC-PROD-014","Inventory","Add/remove control toggle","Sauce Labs Backpack","Button changes to Remove then back to Add to cart."),
("TC-PROD-015","Inventory","Problem user product images","problem_user / secret_sauce","Every product displays its own product image."),
("TC-CART-001","Cart","Open empty cart","standard_user","Cart page opens with no items."),
("TC-CART-002","Cart","Verify selected product","Sauce Labs Backpack","Selected name appears in cart."),
("TC-CART-003","Cart","Verify product price","Sauce Labs Backpack","A positive price appears."),
("TC-CART-004","Cart","Verify quantity","Sauce Labs Backpack","Quantity is 1."),
("TC-CART-005","Cart","Remove product","Sauce Labs Backpack","Cart becomes empty."),
("TC-CART-006","Cart","Remove all products","First two products","Cart becomes empty."),
("TC-CART-007","Cart","Continue shopping","One selected product","Inventory page opens."),
("TC-CART-008","Cart","Proceed to checkout","One selected product","Checkout information page opens."),
("TC-CART-009","Cart","Browser back from cart","One selected product","Inventory page opens."),
("TC-CART-010","Cart","Cart contents persist after browser back","One selected product","Cart item and badge remain after returning to inventory and reopening cart."),
("TC-CHK-001","Checkout","Submit valid customer information","Ada / Lovelace / 10001","Overview page opens."),
("TC-CHK-002","Checkout","Empty first name","blank / Lovelace / 10001","First-name validation appears."),
("TC-CHK-003","Checkout","Empty last name","Ada / blank / 10001","Last-name validation appears."),
("TC-CHK-004","Checkout","Empty postal code","Ada / Lovelace / blank","Postal-code validation appears."),
("TC-CHK-005","Checkout","All fields empty","blank / blank / blank","Required-field validation appears."),
("TC-CHK-006","Checkout","Minimum non-empty fields","A / B / 0","Non-empty values proceed."),
("TC-CHK-007","Checkout","Numeric postal code","Ada / Lovelace / 10001","Overview page opens."),
("TC-CHK-008","Checkout","Alphanumeric postal code","Ada / Lovelace / AB-123","Overview page opens."),
("TC-CHK-009","Checkout","Punctuation in last name","Ada / O'Neil-Smith / 90210","Overview page opens."),
("TC-OVR-001","Overview","Verify item list","Two products","Both selected names appear."),
("TC-OVR-002","Overview","Verify item total","Two products","Subtotal equals sum of line prices."),
("TC-OVR-003","Overview","Verify tax calculation","Two products","Tax equals subtotal multiplied by 8%, rounded to cents."),
("TC-OVR-004","Overview","Verify final total","Two products","Total equals subtotal plus tax."),
("TC-OVR-005","Overview","Cancel checkout","Two products","Inventory page opens."),
("TC-OVR-006","Overview","Finish order","Two products","Completion page opens."),
("TC-ORD-001","Order","Verify confirmation screen","One product","Order confirmation header is visible."),
("TC-ORD-002","Order","Verify confirmation message","One product","Dispatch confirmation text is visible."),
("TC-ORD-003","Order","Back Home","One product","Inventory page opens."),
("TC-ORD-004","Order","Verify cart after order","One product","Cart badge is cleared."),
("TC-LOGOUT-001","Logout","Logout from inventory","standard_user","Login form returns."),
("TC-LOGOUT-002","Logout","Direct inventory access after logout","inventory.html","Login form is required."),
("TC-LOGOUT-003","Logout","Refresh after logout","login page","Login form remains visible."),
("TC-LOGOUT-004","Logout","Login again after logout","standard_user","Inventory page opens."),
("TC-LOGOUT-005","Logout","Logout after cart use","One selected product","Login form returns."),
]
HEADERS = ["Test Case ID", "Module", "Test Scenario", "Preconditions", "Test Data",
           "Test Steps", "Expected Result", "Actual Result", "Status", "Remarks"]
CASE_STEPS = {
    "TC-PROD-015": "Log in as problem_user; collect image sources; verify each product image is distinct.",
    "TC-CART-009": "Open cart from inventory; use browser Back; verify the inventory page.",
    "TC-CART-010": "Add item; open cart; go Back; verify badge; reopen cart; verify item remains.",
}
STEPS = {
    "Login": "Open login page; enter data; submit; inspect route or validation.",
    "Inventory": "Log in; inspect products or perform named sort/cart action; assert result.",
    "Cart": "Log in; prepare cart state; perform named cart action; assert result.",
    "Checkout": "Log in; add a product; enter data; continue; assert validation or overview.",
    "Overview": "Prepare cart and checkout; inspect totals or perform named action.",
    "Order": "Complete checkout; inspect confirmation or return to products; assert result.",
    "Logout": "Log in; perform named logout or access-control action; assert result.",
}
with OUTPUT.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream)
    writer.writerow(HEADERS)
    for test_id, module, scenario, data, expected in CASES:
        remarks = ("Special-account login only; log extra UI quirks only when reproduced."
                   if test_id in {"TC-LOGIN-008","TC-LOGIN-009","TC-LOGIN-010","TC-LOGIN-011"}
                   else "Outcome is populated from JUnit XML after execution.")
        writer.writerow([test_id, module, scenario, "Fresh Chrome session; SauceDemo reachable.",
                         data, CASE_STEPS.get(test_id, STEPS[module]), expected,
                         "Pending execution", "NOT RUN", remarks])
print(f"Wrote {len(CASES)} catalog cases to {OUTPUT}")