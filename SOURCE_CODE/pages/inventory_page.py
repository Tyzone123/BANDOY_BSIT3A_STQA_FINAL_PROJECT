from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    CARDS = (By.CSS_SELECTOR, ".inventory_list .inventory_item")
    NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT = (By.CSS_SELECTOR, "select.product_sort_container")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")
    LOGIN_USERNAME = (By.ID, "user-name")

    def wait_loaded(self):
        self.wait.until(lambda _driver: self.text(self.TITLE) == "Products")
        self.elements(self.CARDS)

    def product_names(self):
        return [item.text for item in self.elements(self.NAMES)]

    def product_prices(self):
        return [item.text for item in self.elements(self.PRICES)]

    def _card(self, product_name):
        def find_card(driver):
            return next((card for card in driver.find_elements(*self.CARDS)
                         if card.find_element(*self.NAMES).text == product_name), False)
        return self.wait.until(find_card)

    def add_product(self, product_name):
        before = self.cart_count()
        card = self._card(product_name)
        button = card.find_element(By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
        self.wait.until(lambda _driver: button.is_displayed() and button.is_enabled())
        button.click()
        self.wait.until(lambda _driver: self.cart_count() == before + 1)

    def remove_product(self, product_name):
        before = self.cart_count()
        card = self._card(product_name)
        button = card.find_element(By.CSS_SELECTOR, "button[data-test^='remove-']")
        self.wait.until(lambda _driver: button.is_displayed() and button.is_enabled())
        button.click()
        self.wait.until(lambda _driver: self.cart_count() == max(0, before - 1))

    def sort_products(self, value):
        self.wait.until(EC.element_to_be_clickable(self.SORT))
        select = Select(self.driver.find_element(*self.SORT))
        names = self.product_names()
        prices = self.product_prices()
        select.select_by_value(value)
        if value in ("az", "za"):
            expected = sorted(names, key=str.lower, reverse=value == "za")
            self.wait.until(lambda _driver: self.product_names() == expected)
        else:
            expected = sorted(prices, key=lambda x: float(x.replace("$", "")),
                              reverse=value == "hilo")
            self.wait.until(lambda _driver: self.product_prices() == expected)

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.click(self.CART_LINK)
        self.url_contains("cart.html")

    def logout(self):
        self.click(self.MENU)
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT)).click()
        self.wait.until(EC.visibility_of_element_located(self.LOGIN_USERNAME))