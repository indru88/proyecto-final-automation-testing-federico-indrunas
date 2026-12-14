from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as expected

from pages.base_page import BasePage
from utils.logger import logger


class CartPage(BasePage):
    CART_LIST = (By.CSS_SELECTOR, '[data-test="cart-list"]')
    PRODUCT = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")
    CHECKOUT = (By.ID, "checkout")

    def products(self):
        self.visible(self.CART_LIST)
        return self.texts(self.PRODUCT)

    def remove_backpack(self):
        logger.info("Quitar Sauce Labs Backpack del carrito")
        self.click(self.REMOVE_BACKPACK)
        self.wait.until(expected.invisibility_of_element_located(self.REMOVE_BACKPACK))

    def checkout(self):
        logger.info("Iniciar checkout")
        self.click(self.CHECKOUT)
