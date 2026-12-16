from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.config import DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = getattr(driver, "wait", None) or WebDriverWait(driver, DEFAULT_TIMEOUT)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        element = self.visible(locator)
        element.clear()
        element.send_keys(value)
        self.wait.until(lambda driver: driver.find_element(*locator).get_attribute("value") == value)

    def text(self, locator):
        return self.visible(locator).text

    def elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def back(self):
        self.driver.back()

    def url_contains(self, fragment):
        return self.wait.until(EC.url_contains(fragment))