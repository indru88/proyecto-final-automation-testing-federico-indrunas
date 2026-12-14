from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage
from utils.logger import logger


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    PRODUCT = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    PRICE = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    SORT = (By.CSS_SELECTOR, '[data-test="product-sort-container"]')
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')

    def title(self):
        return self.visible(self.TITLE).text

    def product_names(self):
        self.visible(self.PRODUCT)
        return self.texts(self.PRODUCT)

    def prices(self):
        self.visible(self.PRICE)
        return [Decimal(price.removeprefix("$")) for price in self.texts(self.PRICE)]

    def sort_low_to_high(self):
        logger.info("Ordenar el catálogo por precio ascendente")
        Select(self.visible(self.SORT)).select_by_value("lohi")

    def add_backpack(self):
        logger.info("Agregar Sauce Labs Backpack al carrito")
        self.click(self.ADD_BACKPACK)

    def open_cart(self):
        logger.info("Abrir el carrito")
        self.click(self.CART)
