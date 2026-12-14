import pytest

from config.config import EXPECTED_PRODUCTS
from pages.checkout_page import CheckoutPage
from tests.case_ids import case_id
from utilities.helpers import cart_with


pytestmark = [pytest.mark.regression]
ITEM = EXPECTED_PRODUCTS[0]


def checkout_page(driver):
    cart = cart_with(driver, [ITEM])
    cart.checkout()
    return CheckoutPage(driver)


@case_id("TC-CHK-001")
@pytest.mark.positive
def test_valid_information_proceeds_to_overview(driver, _case_id):
    page = checkout_page(driver)
    page.fill_information("Ada", "Lovelace", "10001")
    page.continue_checkout()
    assert "checkout-step-two.html" in driver.current_url


@pytest.mark.parametrize("first,last,postal,error", [
    pytest.param("", "Lovelace", "10001", "First Name is required", id="TC-CHK-002"),
    pytest.param("Ada", "", "10001", "Last Name is required", id="TC-CHK-003"),
    pytest.param("Ada", "Lovelace", "", "Postal Code is required", id="TC-CHK-004"),
    pytest.param("", "", "", "First Name is required", id="TC-CHK-005"),
])
@pytest.mark.negative
@pytest.mark.boundary
def test_required_checkout_fields(driver, first, last, postal, error):
    page = checkout_page(driver)
    page.fill_information(first, last, postal)
    page.continue_checkout()
    assert error in page.error_message()


@pytest.mark.parametrize("first,last,postal", [
    pytest.param("A", "B", "0", id="TC-CHK-006"),
    pytest.param("Ada", "Lovelace", "10001", id="TC-CHK-007"),
    pytest.param("Ada", "Lovelace", "AB-123", id="TC-CHK-008"),
    pytest.param("Ada", "O'Neil-Smith", "90210", id="TC-CHK-009"),
])
@pytest.mark.positive
@pytest.mark.boundary
def test_nonempty_checkout_boundaries_are_accepted(driver, first, last, postal):
    page = checkout_page(driver)
    page.fill_information(first, last, postal)
    page.continue_checkout()
    assert "checkout-step-two.html" in driver.current_url