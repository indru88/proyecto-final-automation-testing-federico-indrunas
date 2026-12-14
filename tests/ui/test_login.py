import pytest

from pages.inventory_page import InventoryPage
from utils.data_reader import read_csv

pytestmark = [pytest.mark.ui, pytest.mark.regression]
USERS = read_csv("login_users.csv")
ERROR_MESSAGES = {
    "credentials": "Username and password do not match any user in this service",
    "locked": "Sorry, this user has been locked out.",
}


@pytest.mark.smoke
@pytest.mark.parametrize(
    "user", [row for row in USERS if row["expected_result"] == "inventory"],
    ids=lambda row: f'UI-001-{row["description"]}',
)
def test_valid_login_opens_inventory(driver, login_page, user):
    login_page.login(user["username"], user["password"])
    assert InventoryPage(driver).title() == "Products"


@pytest.mark.parametrize(
    "user", [row for row in USERS if row["expected_result"] != "inventory"],
    ids=lambda row: f'UI-002-{row["description"]}',
)
def test_invalid_login_stays_on_form(login_page, user):
    login_page.login(user["username"], user["password"])
    assert ERROR_MESSAGES[user["expected_result"]] in login_page.error_message()
    assert login_page.form_is_visible()
