import pytest

from config.config import BASE_URL, EXPECTED_PRODUCTS, STANDARD_USER, TEST_PASSWORD
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from tests.case_ids import case_id
from utilities.helpers import logged_in


pytestmark = [pytest.mark.regression]


@case_id("TC-LOGOUT-001")
def test_logout_returns_to_login(driver, _case_id):
    logged_in(driver).logout()
    assert LoginPage(driver).visible(LoginPage.USERNAME).is_displayed()


@case_id("TC-LOGOUT-002")
@pytest.mark.negative
def test_direct_inventory_access_after_logout_is_denied(driver, _case_id):
    logged_in(driver).logout()
    driver.get(f"{BASE_URL}inventory.html")
    assert LoginPage(driver).visible(LoginPage.USERNAME).is_displayed()


@case_id("TC-LOGOUT-003")
def test_refresh_after_logout_keeps_login_page(driver, _case_id):
    logged_in(driver).logout()
    driver.refresh()
    assert LoginPage(driver).visible(LoginPage.USERNAME).is_displayed()


@case_id("TC-LOGOUT-004")
def test_login_works_after_logout(driver, _case_id):
    logged_in(driver).logout()
    page = LoginPage(driver)
    page.login(STANDARD_USER, TEST_PASSWORD)
    InventoryPage(driver).wait_loaded()
    assert "inventory.html" in driver.current_url


@case_id("TC-LOGOUT-005")
def test_logout_after_cart_use(driver, _case_id):
    inventory = logged_in(driver)
    inventory.add_product(EXPECTED_PRODUCTS[0])
    inventory.logout()
    assert LoginPage(driver).visible(LoginPage.USERNAME).is_displayed()