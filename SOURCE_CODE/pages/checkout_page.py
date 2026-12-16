from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST = (By.CSS_SELECTOR, "[data-test='firstName']")
    LAST = (By.CSS_SELECTOR, "[data-test='lastName']")
    POSTAL = (By.CSS_SELECTOR, "[data-test='postalCode']")
    CONTINUE = (By.CSS_SELECTOR, "[data-test='continue']")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def wait_loaded(self):
        self.url_contains("checkout-step-one.html")
        self.visible(self.FIRST)

    def fill_information(self, first, last, postal):
        self.fill(self.FIRST, first)
        self.fill(self.LAST, last)
        self.fill(self.POSTAL, postal)

    def continue_checkout(self):
        self.click(self.CONTINUE)
        self.wait.until(
            lambda driver: "checkout-step-two.html" in driver.current_url
            or any(item.is_displayed() for item in driver.find_elements(*self.ERROR))
        )

    def error_message(self):
        return self.text(self.ERROR)