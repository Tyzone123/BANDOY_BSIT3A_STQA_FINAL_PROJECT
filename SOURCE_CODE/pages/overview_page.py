from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    CANCEL = (By.CSS_SELECTOR, "[data-test='cancel']")
    FINISH = (By.CSS_SELECTOR, "[data-test='finish']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, ".complete-header")
    COMPLETE_TEXT = (By.CSS_SELECTOR, ".complete-text")
    BACK_HOME = (By.CSS_SELECTOR, "[data-test='back-to-products']")

    def names(self):
        return [item.text for item in self.driver.find_elements(*self.NAMES)]

    def prices(self):
        return [item.text for item in self.driver.find_elements(*self.PRICES)]

    def amount(self, locator):
        return self.text(locator).split("$")[-1]

    def cancel(self):
        self.click(self.CANCEL)
        self.url_contains("inventory.html")

    def finish(self):
        self.click(self.FINISH)
        self.url_contains("checkout-complete.html")

    def confirmation(self):
        return self.text(self.COMPLETE_HEADER)

    def back_home(self):
        self.click(self.BACK_HOME)
        self.url_contains("inventory.html")