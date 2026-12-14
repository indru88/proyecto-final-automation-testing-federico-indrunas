from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.logger import logger


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    PRODUCT = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    TOTAL = (By.CSS_SELECTOR, '[data-test="total-label"]')
    FINISH = (By.ID, "finish")
    CONFIRMATION = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def enter_details(self, first_name, last_name, postal_code):
        logger.info("Completar los datos ficticios del checkout")
        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)
        self.fill(self.POSTAL_CODE, postal_code)
        self.click(self.CONTINUE)

    def summary_products(self):
        self.visible(self.TOTAL)
        return self.texts(self.PRODUCT)

    def finish_order(self):
        logger.info("Finalizar la compra")
        self.click(self.FINISH)

    def confirmation(self):
        return self.visible(self.CONFIRMATION).text
