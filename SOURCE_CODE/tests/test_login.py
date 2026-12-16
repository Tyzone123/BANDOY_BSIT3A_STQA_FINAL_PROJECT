import pytest

from config.config import LOCKED_OUT_USER, SPECIAL_USERS, STANDARD_USER, TEST_PASSWORD
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


pytestmark = [pytest.mark.regression]
LOGIN_CASES = [
    pytest.param(STANDARD_USER, TEST_PASSWORD, "inventory.html", None,
                 marks=pytest.mark.positive, id="TC-LOGIN-001"),
    pytest.param("invalid_user", TEST_PASSWORD, None,
                 "Username and password do not match any user in this service",
                 marks=pytest.mark.negative, id="TC-LOGIN-002"),
    pytest.param(STANDARD_USER, "wrong_password", None,
                 "Username and password do not match any user in this service",
                 marks=pytest.mark.negative, id="TC-LOGIN-003"),
    pytest.param("", TEST_PASSWORD, None, "Username is required",
                 marks=[pytest.mark.negative, pytest.mark.boundary], id="TC-LOGIN-004"),
    pytest.param(STANDARD_USER, "", None, "Password is required",
                 marks=[pytest.mark.negative, pytest.mark.boundary], id="TC-LOGIN-005"),
    pytest.param("", "", None, "Username is required",
                 marks=[pytest.mark.negative, pytest.mark.boundary], id="TC-LOGIN-006"),
    pytest.param(LOCKED_OUT_USER, TEST_PASSWORD, None, "locked out",
                 marks=[pytest.mark.negative, pytest.mark.special_account], id="TC-LOGIN-007"),
    *[
        pytest.param(user, TEST_PASSWORD, "inventory.html", None,
                     marks=[pytest.mark.positive, pytest.mark.special_account],
                     id=f"TC-LOGIN-{index:03}")
        for index, user in enumerate(SPECIAL_USERS, 8)
    ],
]


@pytest.mark.parametrize("username,password,url_part,error_part", LOGIN_CASES)
def test_login_outcomes(driver, username, password, url_part, error_part):
    page = LoginPage(driver).open()
    page.login(username, password)
    if url_part:
        InventoryPage(driver).wait_loaded()
        assert url_part in driver.current_url
    else:
        assert error_part.lower() in page.error_message().lower()