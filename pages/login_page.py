from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.logger import logger


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, '[data-test="error"]')

    def open(self, base_url):
        logger.info("Abrir el formulario de login")
        self.driver.get(f"{base_url}/")

    def login(self, username, password):
        logger.info("Enviar el formulario de login")
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def error_message(self):
        return self.visible(self.ERROR).text

    def form_is_visible(self):
        return self.visible(self.SUBMIT).is_displayed()
