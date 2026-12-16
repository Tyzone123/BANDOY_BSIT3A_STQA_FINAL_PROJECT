from decimal import Decimal

import pytest

from config.config import EXPECTED_PRODUCTS
from pages.inventory_page import InventoryPage
from pages.overview_page import OverviewPage
from tests.case_ids import case_id
from utilities.helpers import checkout_with, money


pytestmark = [pytest.mark.regression]
ITEMS = EXPECTED_PRODUCTS[:2]


@case_id("TC-OVR-001")
def test_overview_lists_selected_items(driver, _case_id):
    checkout_with(driver, ITEMS)
    page = OverviewPage(driver)
    page.url_contains("checkout-step-two.html")
    assert page.names() == list(ITEMS)


@case_id("TC-OVR-002")
def test_overview_item_total_equals_line_items(driver, _case_id):
    checkout_with(driver, ITEMS)
    page = OverviewPage(driver)
    page.url_contains("checkout-step-two.html")
    assert money(page.amount(page.SUBTOTAL)) == sum(map(money, page.prices()))


@case_id("TC-OVR-003")
def test_overview_tax_is_eight_percent(driver, _case_id):
    checkout_with(driver, ITEMS)
    page = OverviewPage(driver)
    page.url_contains("checkout-step-two.html")
    expected = (money(page.amount(page.SUBTOTAL)) * Decimal("0.08")).quantize(Decimal("0.01"))
    assert money(page.amount(page.TAX)) == expected


@case_id("TC-OVR-004")
def test_overview_total_is_subtotal_plus_tax(driver, _case_id):
    checkout_with(driver, ITEMS)
    page = OverviewPage(driver)
    page.url_contains("checkout-step-two.html")
    assert money(page.amount(page.TOTAL)) == (
        money(page.amount(page.SUBTOTAL)) + money(page.amount(page.TAX))
    )


@case_id("TC-OVR-005")
def test_cancel_overview_returns_to_inventory(driver, _case_id):
    checkout_with(driver, ITEMS)
    OverviewPage(driver).cancel()
    InventoryPage(driver).wait_loaded()
    assert "inventory.html" in driver.current_url


@case_id("TC-OVR-006")
def test_finish_order_opens_completion_page(driver, _case_id):
    checkout_with(driver, ITEMS)
    OverviewPage(driver).finish()
    assert "checkout-complete.html" in driver.current_url


@case_id("TC-ORD-001")
def test_order_confirmation_is_visible(driver, _case_id):
    checkout_with(driver, [ITEMS[0]])
    page = OverviewPage(driver)
    page.finish()
    assert page.confirmation() == "Thank you for your order!"


@case_id("TC-ORD-002")
def test_order_confirmation_message(driver, _case_id):
    checkout_with(driver, [ITEMS[0]])
    page = OverviewPage(driver)
    page.finish()
    assert "Your order has been dispatched" in page.text(page.COMPLETE_TEXT)


@case_id("TC-ORD-003")
def test_back_home_returns_to_inventory(driver, _case_id):
    checkout_with(driver, [ITEMS[0]])
    page = OverviewPage(driver)
    page.finish()
    page.back_home()
    InventoryPage(driver).wait_loaded()
    assert "inventory.html" in driver.current_url


@case_id("TC-ORD-004")
def test_completed_order_leaves_cart_empty(driver, _case_id):
    checkout_with(driver, [ITEMS[0]])
    page = OverviewPage(driver)
    page.finish()
    page.back_home()
    inventory = InventoryPage(driver)
    inventory.wait_loaded()
    assert inventory.cart_count() == 0