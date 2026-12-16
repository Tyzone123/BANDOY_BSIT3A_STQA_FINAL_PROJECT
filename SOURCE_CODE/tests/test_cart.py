import pytest

from config.config import EXPECTED_PRODUCTS
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from tests.case_ids import case_id
from utilities.helpers import cart_with, logged_in, money


pytestmark = [pytest.mark.regression]
ITEM = EXPECTED_PRODUCTS[0]


@case_id("TC-CART-001")
def test_cart_page_opens_empty(driver, _case_id):
    logged_in(driver).open_cart()
    cart = CartPage(driver)
    cart.wait_loaded()
    assert cart.names() == []


@case_id("TC-CART-002")
def test_cart_shows_selected_product(driver, _case_id):
    assert cart_with(driver, [ITEM]).names() == [ITEM]


@case_id("TC-CART-003")
def test_cart_shows_selected_product_price(driver, _case_id):
    prices = cart_with(driver, [ITEM]).prices()
    assert len(prices) == 1 and money(prices[0]) > 0


@case_id("TC-CART-004")
def test_cart_quantity_is_one(driver, _case_id):
    assert cart_with(driver, [ITEM]).quantities() == [1]


@case_id("TC-CART-005")
def test_remove_product_from_cart(driver, _case_id):
    cart = cart_with(driver, [ITEM])
    cart.remove(ITEM)
    assert cart.names() == []


@case_id("TC-CART-006")
def test_remove_all_products_from_cart(driver, _case_id):
    cart = cart_with(driver, EXPECTED_PRODUCTS[:2])
    for name in EXPECTED_PRODUCTS[:2]:
        cart.remove(name)
    assert cart.names() == []


@case_id("TC-CART-007")
def test_continue_shopping_returns_to_inventory(driver, _case_id):
    cart_with(driver, [ITEM]).continue_shopping()
    InventoryPage(driver).wait_loaded()
    assert "inventory.html" in driver.current_url


@case_id("TC-CART-008")
def test_checkout_button_opens_information_page(driver, _case_id):
    cart_with(driver, [ITEM]).checkout()
    assert "checkout-step-one.html" in driver.current_url

@case_id("TC-CART-009")
def test_browser_back_from_cart_returns_to_inventory(driver, _case_id):
    cart_with(driver, [ITEM])
    CartPage(driver).browser_back()
    InventoryPage(driver).wait_loaded()
    assert "inventory.html" in driver.current_url


@case_id("TC-CART-010")
def test_cart_contents_persist_after_browser_back(driver, _case_id):
    inventory = logged_in(driver)
    inventory.add_product(ITEM)
    inventory.open_cart()
    cart = CartPage(driver)
    cart.wait_loaded()
    assert cart.names() == [ITEM]
    cart.browser_back()
    inventory.wait_loaded()
    assert inventory.cart_count() == 1
    inventory.open_cart()
    cart.wait_loaded()
    assert cart.names() == [ITEM]
