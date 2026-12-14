import pytest

from pages.cart_page import CartPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_ui_004_cart_reflects_product_addition_and_removal(driver, inventory):
    inventory.add_backpack()
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.products() == ["Sauce Labs Backpack"]

    cart.remove_backpack()

    assert cart.products() == []
