from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    QUANTITIES = (By.CSS_SELECTOR, ".cart_quantity")
    CONTINUE = (By.CSS_SELECTOR, "[data-test='continue-shopping']")
    CHECKOUT = (By.CSS_SELECTOR, "[data-test='checkout']")

    def wait_loaded(self):
        self.url_contains("cart.html")
        self.wait.until(lambda _driver: self.text(self.TITLE) == "Your Cart")

    def names(self):
        return [item.text for item in self.driver.find_elements(*self.NAMES)]

    def prices(self):
        return [item.text for item in self.driver.find_elements(*self.PRICES)]

    def quantities(self):
        return [int(item.text) for item in self.driver.find_elements(*self.QUANTITIES)]

    def remove(self, product_name):
        for item in self.driver.find_elements(*self.ITEMS):
            if item.find_element(*self.NAMES).text == product_name:
                button = item.find_element(By.CSS_SELECTOR, "button[data-test^='remove-']")
                self.wait.until(lambda _driver: button.is_displayed() and button.is_enabled())
                button.click()
                self.wait.until(lambda _driver: product_name not in self.names())
                return
        raise AssertionError(f"Cart item not found: {product_name}")

    def continue_shopping(self):
        self.click(self.CONTINUE)
        self.url_contains("inventory.html")

    def browser_back(self):
        self.back()
        self.url_contains("inventory.html")

    def checkout(self):
        self.click(self.CHECKOUT)
        self.url_contains("checkout-step-one.html")