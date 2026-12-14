import pytest
from faker import Faker

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_reader import read_json
from utils.logger import logger

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.e2e
@pytest.mark.parametrize(
    "customer", read_json("checkout_data.json"), ids=lambda item: f'UI-005-{item["id"]}'
)
def test_checkout_confirms_purchase(driver, inventory, customer):
    if "seed" in customer:
        fake = Faker("en_US")
        fake.seed_instance(customer["seed"])
        logger.info("Generar datos de checkout con semilla %s", customer["seed"])
        first_name, last_name = fake.first_name(), fake.last_name()
    else:
        first_name, last_name = customer["first_name"], customer["last_name"]

    inventory.add_backpack()
    inventory.open_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.enter_details(first_name, last_name, customer["postal_code"])
    assert checkout.summary_products() == ["Sauce Labs Backpack"]

    checkout.finish_order()

    assert checkout.confirmation() == "Thank you for your order!"
