from decimal import Decimal

from config.config import STANDARD_USER, TEST_PASSWORD
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage


def money(value):
    return Decimal(value.replace("$", "").replace(",", "").strip())


def logged_in(driver, username=STANDARD_USER):
    page = LoginPage(driver).open()
    page.login(username, TEST_PASSWORD)
    InventoryPage(driver).wait_loaded()
    return InventoryPage(driver)


def cart_with(driver, products):
    inventory = logged_in(driver)
    for product in products:
        inventory.add_product(product)
    inventory.open_cart()
    cart = CartPage(driver)
    cart.wait_loaded()
    return cart


def checkout_with(driver, products, first="Ada", last="Lovelace", postal="10001"):
    cart = cart_with(driver, products)
    cart.checkout()
    page = CheckoutPage(driver)
    page.wait_loaded()
    page.fill_information(first, last, postal)
    page.continue_checkout()
    return page


def overview_with(driver, products):
    checkout_with(driver, products)
    OverviewPage(driver).url_contains("checkout-step-two.html")
    return OverviewPage(driver)