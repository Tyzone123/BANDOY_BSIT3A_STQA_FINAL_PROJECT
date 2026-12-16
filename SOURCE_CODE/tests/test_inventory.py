from decimal import Decimal

import pytest
from selenium.webdriver.common.by import By

from config.config import EXPECTED_PRODUCTS
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from tests.case_ids import case_id
from utilities.helpers import logged_in, money


pytestmark = [pytest.mark.regression]


@case_id("TC-PROD-001")
def test_inventory_loads(driver, _case_id):
    page = LoginPage(driver).open()
    page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    inventory.wait_loaded()
    assert inventory.text(inventory.TITLE) == "Products"


@case_id("TC-PROD-002")
def test_inventory_has_six_products(driver, _case_id):
    assert len(logged_in(driver).product_names()) == 6


@case_id("TC-PROD-003")
def test_inventory_product_names(driver, _case_id):
    assert tuple(logged_in(driver).product_names()) == EXPECTED_PRODUCTS


@case_id("TC-PROD-004")
def test_inventory_prices_are_positive(driver, _case_id):
    assert all(money(price) > Decimal("0") for price in logged_in(driver).product_prices())


@case_id("TC-PROD-005")
def test_product_descriptions_are_visible(driver, _case_id):
    page = logged_in(driver)
    descriptions = page.elements((By.CSS_SELECTOR, ".inventory_item_desc"))
    assert len(descriptions) == 6
    assert all(item.text.strip() for item in descriptions)


@case_id("TC-PROD-006")
def test_each_product_has_add_control(driver, _case_id):
    page = logged_in(driver)
    buttons = page.driver.find_elements(By.CSS_SELECTOR, ".inventory_item button")
    assert len(buttons) == 6
    assert all(button.is_enabled() for button in buttons)


@case_id("TC-PROD-007")
def test_add_one_product_updates_badge(driver, _case_id):
    page = logged_in(driver)
    page.add_product(EXPECTED_PRODUCTS[0])
    assert page.cart_count() == 1


@case_id("TC-PROD-008")
def test_add_two_products_updates_badge(driver, _case_id):
    page = logged_in(driver)
    for name in EXPECTED_PRODUCTS[:2]:
        page.add_product(name)
    assert page.cart_count() == 2


@case_id("TC-PROD-009")
def test_remove_product_updates_badge(driver, _case_id):
    page = logged_in(driver)
    page.add_product(EXPECTED_PRODUCTS[0])
    page.remove_product(EXPECTED_PRODUCTS[0])
    assert page.cart_count() == 0


@pytest.mark.parametrize("sort_value,reverse", [
    pytest.param("az", False, id="TC-PROD-010"),
    pytest.param("za", True, id="TC-PROD-011"),
])
def test_sort_products_by_name(driver, sort_value, reverse):
    page = logged_in(driver)
    page.sort_products(sort_value)
    names = page.product_names()
    assert names == sorted(names, key=str.lower, reverse=reverse)


@pytest.mark.parametrize("sort_value,reverse", [
    pytest.param("lohi", False, id="TC-PROD-012"),
    pytest.param("hilo", True, id="TC-PROD-013"),
])
def test_sort_products_by_price(driver, sort_value, reverse):
    page = logged_in(driver)
    page.sort_products(sort_value)
    prices = [money(value) for value in page.product_prices()]
    assert prices == sorted(prices, reverse=reverse)


@case_id("TC-PROD-014")
def test_add_remove_button_toggles(driver, _case_id):
    page = logged_in(driver)
    name = EXPECTED_PRODUCTS[0]
    page.add_product(name)
    assert page._card(name).find_element(By.CSS_SELECTOR, "button").text == "Remove"
    page.remove_product(name)
    assert page._card(name).find_element(By.CSS_SELECTOR, "button").text == "Add to cart"


@case_id("TC-PROD-015")
@pytest.mark.special_account
def test_problem_user_product_images_are_product_specific(driver, _case_id):
    page = logged_in(driver, username="problem_user")
    image_sources = page.product_image_sources()
    assert len(image_sources) == len(EXPECTED_PRODUCTS)
    assert len(set(image_sources)) == len(EXPECTED_PRODUCTS), (
        "problem_user maps multiple products to the same image asset"
    )
