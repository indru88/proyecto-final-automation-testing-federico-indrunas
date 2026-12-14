import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_csv


@pytest.fixture
def login_page(driver, base_url):
    page = LoginPage(driver)
    page.open(base_url)
    return page


@pytest.fixture
def inventory(driver, login_page):
    user = next(row for row in read_csv("login_users.csv") if row["expected_result"] == "inventory")
    login_page.login(user["username"], user["password"])
    return InventoryPage(driver)
