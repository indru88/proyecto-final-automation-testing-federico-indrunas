from selenium.webdriver.support import expected_conditions as expected
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def visible(self, locator):
        return self.wait.until(expected.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(expected.element_to_be_clickable(locator)).click()

    def fill(self, locator, value):
        element = self.visible(locator)
        element.clear()
        element.send_keys(value)

    def texts(self, locator):
        return [element.text for element in self.driver.find_elements(*locator)]
